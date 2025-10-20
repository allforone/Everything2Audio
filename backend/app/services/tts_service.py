"""
TTS Service - Convert text to speech using various TTS engines
"""

import asyncio
import os
from enum import Enum
from pathlib import Path
from typing import Optional
import edge_tts


class TTSEngine(str, Enum):
    """Supported TTS engines"""
    EDGE = "edge"
    OPENAI = "openai"
    AZURE = "azure"


class TTSService:
    """Text-to-Speech conversion service"""

    def __init__(self):
        self.temp_dir = Path("temp_audio_segments")
        self.temp_dir.mkdir(exist_ok=True)

    async def convert(
        self,
        text: str,
        output_file: str,
        engine: TTSEngine = TTSEngine.EDGE,
        voice: str = "zh-CN-XiaoxiaoNeural",
        rate: str = "+0%",
        volume: str = "+0%",
        max_concurrent: int = 10,
        proxy: Optional[str] = None
    ):
        """
        Convert text to speech

        Args:
            text: Text content to convert
            output_file: Output audio file path
            engine: TTS engine to use
            voice: Voice ID
            rate: Speech rate
            volume: Speech volume
            max_concurrent: Maximum concurrent conversion tasks
            proxy: HTTP proxy URL
        """
        if engine == TTSEngine.EDGE:
            await self._convert_with_edge_tts(
                text, output_file, voice, rate, volume, max_concurrent, proxy
            )
        elif engine == TTSEngine.OPENAI:
            await self._convert_with_openai_tts(text, output_file, voice)
        elif engine == TTSEngine.AZURE:
            await self._convert_with_azure_tts(text, output_file, voice, rate)
        else:
            raise ValueError(f"Unsupported TTS engine: {engine}")

    def _split_text(self, text: str, max_length: int = 3000) -> list:
        """Split long text into segments"""
        segments = []
        current_segment = ""

        paragraphs = text.split('\n')

        for para in paragraphs:
            if len(current_segment) + len(para) + 1 <= max_length:
                current_segment += para + "\n"
            else:
                if current_segment:
                    segments.append(current_segment.strip())
                current_segment = para + "\n"

        if current_segment:
            segments.append(current_segment.strip())

        return segments

    async def _convert_segment(
        self,
        text: str,
        output_file: str,
        voice: str,
        rate: str,
        volume: str,
        semaphore: asyncio.Semaphore
    ) -> bool:
        """Convert a single text segment"""
        async with semaphore:
            try:
                communicate = edge_tts.Communicate(
                    text, voice, rate=rate, volume=volume
                )
                await communicate.save(output_file)
                return True
            except Exception as e:
                print(f"Segment conversion failed: {e}")
                return False

    async def _convert_with_edge_tts(
        self,
        text: str,
        output_file: str,
        voice: str,
        rate: str,
        volume: str,
        max_concurrent: int,
        proxy: Optional[str]
    ):
        """Convert using Edge TTS"""
        # Set proxy if provided
        if proxy:
            os.environ['HTTP_PROXY'] = proxy
            os.environ['HTTPS_PROXY'] = proxy

        # Split text into segments
        segments = self._split_text(text, max_length=3000)
        total_segments = len(segments)

        # Create semaphore for concurrency control
        semaphore = asyncio.Semaphore(max_concurrent)

        # Create conversion tasks
        tasks = []
        segment_files = []

        for i, segment in enumerate(segments, 1):
            segment_file = self.temp_dir / f"segment_{i:04d}.mp3"
            segment_files.append(segment_file)
            task = self._convert_segment(
                segment, str(segment_file), voice, rate, volume, semaphore
            )
            tasks.append(task)

        # Execute all tasks concurrently
        results = await asyncio.gather(*tasks, return_exceptions=True)

        # Filter successful segments
        successful_files = [
            str(f) for f, result in zip(segment_files, results) if result is True
        ]

        if not successful_files:
            raise Exception("All segments failed to convert")

        # Merge audio files
        await self._merge_audio_files(successful_files, output_file)

        # Clean up temporary files
        for f in segment_files:
            if f.exists():
                f.unlink()

    async def _merge_audio_files(self, segment_files: list, output_file: str):
        """Merge multiple audio files into one"""
        import subprocess

        try:
            # Create file list for ffmpeg
            list_file = self.temp_dir / "filelist.txt"
            with open(list_file, 'w', encoding='utf-8') as f:
                for seg_file in segment_files:
                    abs_path = Path(seg_file).absolute()
                    f.write(f"file '{abs_path}'\n")

            # Use ffmpeg to merge
            subprocess.run([
                'ffmpeg', '-f', 'concat', '-safe', '0',
                '-i', str(list_file), '-c', 'copy', output_file, '-y'
            ], check=True, capture_output=True)

            # Clean up list file
            list_file.unlink()

        except FileNotFoundError:
            # Fallback: simple binary concatenation
            with open(output_file, 'wb') as outfile:
                for seg_file in segment_files:
                    with open(seg_file, 'rb') as infile:
                        outfile.write(infile.read())

    async def _convert_with_openai_tts(
        self,
        text: str,
        output_file: str,
        voice: str
    ):
        """Convert using OpenAI TTS (placeholder for Phase 2)"""
        raise NotImplementedError("OpenAI TTS will be implemented in Phase 2")

    async def _convert_with_azure_tts(
        self,
        text: str,
        output_file: str,
        voice: str,
        rate: str
    ):
        """Convert using Azure TTS (placeholder for Phase 2)"""
        raise NotImplementedError("Azure TTS will be implemented in Phase 2")

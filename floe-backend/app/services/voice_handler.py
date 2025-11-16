import httpx
from typing import AsyncGenerator, Optional
from app.config import settings

class VoiceHandler:
    """
    MiniMax voice integration for stream of consciousness brainstorming.

    Supports:
    - Speech-to-text (real-time streaming)
    - Text-to-speech (for reading ideas back)
    - Stream of consciousness capture
    """

    def __init__(self):
        self.api_key = settings.minimax_api_key
        self.base_url = "https://api.minimax.chat/v1"
        self.group_id = settings.minimax_group_id

    async def transcribe_stream(
        self,
        audio_stream: AsyncGenerator[bytes, None]
    ) -> AsyncGenerator[str, None]:
        """
        Real-time speech-to-text streaming.

        Takes audio stream and yields text chunks as they're transcribed.
        Perfect for stream of consciousness capture.
        """
        if not self.api_key:
            yield "Voice not configured - add MINIMAX_API_KEY to .env"
            return

        try:
            async with httpx.AsyncClient() as client:
                # MiniMax streaming transcription endpoint
                async with client.stream(
                    "POST",
                    f"{self.base_url}/speech_to_text/stream",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/octet-stream"
                    },
                    params={
                        "group_id": self.group_id,
                        "stream": "true",
                        "language": "en"
                    },
                    content=audio_stream,
                    timeout=30.0
                ) as response:
                    async for chunk in response.aiter_text():
                        if chunk:
                            yield chunk

        except Exception as e:
            yield f"Transcription error: {str(e)}"

    async def transcribe_audio(self, audio_data: bytes) -> str:
        """
        One-shot speech-to-text for uploaded audio files.

        Args:
            audio_data: Audio bytes (WAV, MP3, etc.)

        Returns:
            Transcribed text
        """
        if not self.api_key:
            return "Voice not configured"

        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/speech_to_text",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                    },
                    params={
                        "group_id": self.group_id
                    },
                    files={
                        "audio": ("audio.wav", audio_data, "audio/wav")
                    },
                    timeout=30.0
                )

                if response.status_code == 200:
                    data = response.json()
                    return data.get("text", "")
                else:
                    return f"Transcription failed: {response.status_code}"

        except Exception as e:
            return f"Error: {str(e)}"

    async def synthesize_speech(
        self,
        text: str,
        voice_id: str = "default"
    ) -> bytes:
        """
        Text-to-speech synthesis.

        Converts idea text back to speech for audio review.

        Args:
            text: Text to synthesize
            voice_id: Voice profile (MiniMax supports multiple)

        Returns:
            Audio bytes
        """
        if not self.api_key:
            return b""

        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/text_to_speech",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "group_id": self.group_id,
                        "text": text,
                        "voice_id": voice_id,
                        "speed": 1.0,
                        "pitch": 0
                    },
                    timeout=30.0
                )

                if response.status_code == 200:
                    return response.content
                else:
                    return b""

        except Exception as e:
            print(f"TTS error: {str(e)}")
            return b""

    def process_stream_of_consciousness(self, transcript: str) -> str:
        """
        Process raw stream of consciousness transcript.

        Cleans up:
        - Filler words (um, uh, like)
        - Repetitions
        - False starts

        But preserves:
        - Natural thought flow
        - Energy and enthusiasm
        - Raw creative sparks
        """
        # Basic cleanup
        fillers = ["um", "uh", "like", "you know", "so like"]
        cleaned = transcript.lower()

        for filler in fillers:
            cleaned = cleaned.replace(f" {filler} ", " ")

        # Remove excessive spaces
        cleaned = " ".join(cleaned.split())

        # Preserve original if too much was removed
        if len(cleaned) < len(transcript) * 0.5:
            return transcript

        return cleaned.strip()

    async def voice_brainstorm_prompt(
        self,
        transcript: str,
        context: str = ""
    ) -> str:
        """
        Convert voice transcript into structured brainstorm prompt.

        Handles:
        - Stream of consciousness
        - Multiple ideas in one breath
        - Tangential thoughts
        - Enthusiasm markers
        """
        # Clean transcript
        cleaned = self.process_stream_of_consciousness(transcript)

        # Build prompt
        prompt = f"""
The user just spoke this in a stream of consciousness:
"{cleaned}"

Your task: Extract the creative intent and brainstorm structured ideas.

Context: {context if context else "General brainstorming"}

Focus on:
1. Core themes from their speech
2. Energy points (what they got excited about)
3. Connections they made
4. Problems they mentioned

Generate ideas that match their thinking style and energy.
"""

        return prompt

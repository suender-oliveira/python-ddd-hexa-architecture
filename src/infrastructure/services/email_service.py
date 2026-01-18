from typing import Optional
from abc import ABC, abstractmethod


class EmailServiceInterface(ABC):
    """Interface for email service."""
    
    @abstractmethod
    def send_email(
        self,
        to: str,
        subject: str,
        body: str,
        html_body: Optional[str] = None
    ) -> bool:
        """Send an email."""
        pass


class MockEmailService(EmailServiceInterface):
    """Mock email service for development/testing."""
    
    def send_email(
        self,
        to: str,
        subject: str,
        body: str,
        html_body: Optional[str] = None
    ) -> bool:
        """Mock send email - just logs the email details."""
        print(f"[MOCK EMAIL] To: {to}")
        print(f"[MOCK EMAIL] Subject: {subject}")
        print(f"[MOCK EMAIL] Body: {body[:50]}...")
        if html_body:
            print(f"[MOCK EMAIL] HTML Body: {html_body[:50]}...")
        return True
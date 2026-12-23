from datetime import datetime
from pydantic import BaseModel


class HandshakeEntrypoint(BaseModel):
    serviceName: str
    baseUrl: str
    token: str
    expiration: datetime


class HandshakeAccount(BaseModel):
    accountId: int
    backupDate: None | int = None
    features: None | list = None
    lastLogin: None | int = None
    subscriptionDate: None | int = None


class HandshakeAnswer(BaseModel):
    appID: int
    entrypoints: list[HandshakeEntrypoint]
    account: HandshakeAccount | None

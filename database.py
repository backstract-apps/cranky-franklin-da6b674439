

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-3c918b657d154297997127b38d77b91e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzk5NjI2NDAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWU2ZTBhLTZkMDEtNzI3Ny05YTdjLTdlMzZmNDMzZmUyYiJdfSwicnciOnsibnMiOlsiMDE5ZTZlMGEtNmQwMS03Mjc3LTlhN2MtN2UzNmY0MzNmZTJiIl19fSwicmlkIjoiOTUwZDVkZmQtZWYzYi00OTg0LTkxM2YtNDExMjhmMzk5ZjJjIn0.URBCWZBZIbW3D2G0jplByB-meku6ysTIP3l9JXja9KXge0YBckiPar1ULyGsi0HTnTz1nD3-PuJaeIjIQyTtBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


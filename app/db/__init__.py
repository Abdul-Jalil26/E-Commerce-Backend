from app.db.base import Base

# Do not import session/engine at package import time to avoid loading
# application settings (which may require runtime env vars). Import
# `SessionLocal`, `engine`, and `get_db` directly from
# `app.db.session` where needed.


from enum import Enum


class UserStatus(str, Enum):
    UNVERIFIED = "unverified"
    ACTIVE = "active"
    BANNED = "banned"
    BLOCKED = "blocked"
    DELETED = "deleted"


class UserRole(str, Enum):
    USER = "user"
    ADMIN = "admin"

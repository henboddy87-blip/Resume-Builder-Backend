from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(200), unique=True, index=True, nullable=True)
    email = Column(String(200), unique=True, index=True, nullable=False)
    hashed_password = Column(String(200), nullable=True)
    full_name = Column(String(200))
    avatar_url = Column(String(500), nullable=True)
    
    is_active = Column(Integer, default=1)
    is_verified = Column(Integer, default=0)
    
    provider = Column(String(50), default="local")
    google_id = Column(String(200), unique=True, nullable=True)
    github_id = Column(String(200), unique=True, nullable=True)
    facebook_id = Column(String(200), unique=True, nullable=True)
    apple_id = Column(String(200), unique=True, nullable=True)
    
    role = Column(String(50), default="user")
    status = Column(String(50), default="active")
    
    last_login = Column(DateTime(timezone=True), nullable=True)
    favorite_templates = Column(JSON, default=list)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    resumes = relationship("Resume", back_populates="owner")
    job_applications = relationship("JobApplication", back_populates="user")
    sessions = relationship("Session", back_populates="user", cascade="all, delete-orphan")
    refresh_tokens = relationship("RefreshToken", back_populates="user", cascade="all, delete-orphan")
    oauth_providers = relationship("OAuthProvider", back_populates="user", cascade="all, delete-orphan")


from sqlalchemy import Boolean

class Session(Base):
    __tablename__ = "sessions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    session_token = Column(String(500), unique=True, index=True)
    ip_address = Column(String(50), nullable=True)
    user_agent = Column(String(500), nullable=True)
    expires_at = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    user = relationship("User", back_populates="sessions")


class RefreshToken(Base):
    __tablename__ = "refresh_tokens"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    token = Column(String(500), unique=True, index=True)
    expires_at = Column(DateTime(timezone=True))
    is_revoked = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    user = relationship("User", back_populates="refresh_tokens")


class PasswordResetToken(Base):
    __tablename__ = "password_reset_tokens"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    token = Column(String(500), unique=True, index=True)
    expires_at = Column(DateTime(timezone=True))
    used = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class EmailVerificationToken(Base):
    __tablename__ = "email_verification_tokens"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    token = Column(String(500), unique=True, index=True)
    expires_at = Column(DateTime(timezone=True))
    used = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class OAuthProvider(Base):
    __tablename__ = "oauth_providers"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    provider = Column(String(50))
    provider_user_id = Column(String(200))
    access_token = Column(Text, nullable=True)
    refresh_token = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    user = relationship("User", back_populates="oauth_providers")


class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    full_name = Column(String(200), nullable=False)
    email = Column(String(200), nullable=False)
    phone = Column(String(50))
    location = Column(String(200))
    linkedin = Column(String(300))
    website = Column(String(300))
    summary = Column(Text)
    photo_url = Column(String(500), nullable=True)

    # JSON fields for nested data
    personal_details = Column(JSON, default=dict)
    social_links = Column(JSON, default=dict)

    # JSON fields for list-based sections
    experience = Column(JSON, default=list)   # List of work experience dicts
    education = Column(JSON, default=list)    # List of education dicts
    skills = Column(JSON, default=list)       # List of skill strings
    projects = Column(JSON, default=list)     # List of project dicts
    certifications = Column(JSON, default=list)  # List of cert dicts
    licenses = Column(JSON, default=list)        # List of license dicts
    awards = Column(JSON, default=list)          # List of award dicts
    publications = Column(JSON, default=list)    # List of publication dicts
    research = Column(JSON, default=list)        # List of research dicts
    conferences = Column(JSON, default=list)     # List of conference dicts
    volunteer = Column(JSON, default=list)       # List of volunteer dicts
    internships = Column(JSON, default=list)     # List of internship dicts
    languages = Column(JSON, default=list)       # List of language dicts
    interests = Column(JSON, default=list)       # List of interest dicts
    hobbies = Column(JSON, default=list)         # List of hobby dicts
    references = Column(JSON, default=list)      # List of reference dicts
    achievements = Column(JSON, default=list)
    leadership = Column(JSON, default=list)
    extracurricular = Column(JSON, default=list)
    memberships = Column(JSON, default=list)
    patents = Column(JSON, default=list)
    training = Column(JSON, default=list)
    workshops = Column(JSON, default=list)
    courses = Column(JSON, default=list)

    template = Column(String(50), default="modern")
    customization = Column(JSON, default=dict)
    views = Column(Integer, default=0)
    downloads = Column(Integer, default=0)
    is_archived = Column(Integer, default=0)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    owner = relationship("User", back_populates="resumes")


class JobApplication(Base):
    __tablename__ = "job_applications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    company = Column(String(200), nullable=False)
    position = Column(String(200), nullable=False)
    status = Column(String(50), default="Applied") # Applied, Interviewing, Offered, Rejected
    date_applied = Column(String(50))
    notes = Column(Text, nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    user = relationship("User", back_populates="job_applications")

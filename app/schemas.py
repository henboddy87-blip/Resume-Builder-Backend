from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime


class WorkExperience(BaseModel):
    company: str
    position: str
    start_date: str
    end_date: Optional[str] = "Present"
    description: str
    location: Optional[str] = ""
    company_logo: Optional[str] = ""
    employment_type: Optional[str] = ""
    industry: Optional[str] = ""
    department: Optional[str] = ""
    work_model: Optional[str] = ""
    currently_working: Optional[bool] = False
    achievements: Optional[str] = ""
    technologies: Optional[str] = ""
    team_size: Optional[str] = ""
    supervisor: Optional[str] = ""
    salary: Optional[str] = ""
    references: Optional[str] = ""


class Education(BaseModel):
    institution: str
    university: Optional[str] = ""
    degree: str
    field: str
    country: Optional[str] = ""
    gpa: Optional[str] = ""
    honors: Optional[str] = ""
    start_date: Optional[str] = ""
    end_date: Optional[str] = ""
    graduation_date: Optional[str] = ""
    activities: Optional[str] = ""
    coursework: Optional[str] = ""
    description: Optional[str] = ""

class SkillItem(BaseModel):
    name: str
    category: Optional[str] = "Technical Skills"
    level: Optional[str] = ""


class Project(BaseModel):
    name: str
    description: str
    technologies: str
    github_url: Optional[str] = ""
    url: str
    team_size: Optional[str] = ""
    role: Optional[str] = ""
    start_date: Optional[str] = ""
    end_date: Optional[str] = ""
    screenshots: Optional[str] = ""
    achievements: Optional[str] = ""


class Certification(BaseModel):
    name: str
    issuer: str
    credential_id: Optional[str] = ""
    date: str
    expiration_date: Optional[str] = ""
    url: str


class License(BaseModel):
    name: str
    authority: str
    number: Optional[str] = ""
    issue_date: str
    expiration_date: Optional[str] = ""


class Award(BaseModel):
    name: str
    organization: str
    year: str
    description: Optional[str] = ""


class Publication(BaseModel):
    title: str
    publisher: str
    date: str
    doi: Optional[str] = ""
    url: Optional[str] = ""
    authors: Optional[str] = ""


class Research(BaseModel):
    title: str
    institution: str
    description: str
    publication: Optional[str] = ""


class Conference(BaseModel):
    name: str
    role: str
    date: str
    location: str


class Volunteer(BaseModel):
    organization: str
    position: str
    description: str
    duration: str


class Language(BaseModel):
    name: str
    reading: Optional[str] = ""
    writing: Optional[str] = ""
    listening: Optional[str] = ""
    speaking: Optional[str] = ""
    fluency: str


class Interest(BaseModel):
    name: str


class Hobby(BaseModel):
    name: str


class Reference(BaseModel):
    name: str
    position: str
    company: str
    email: Optional[str] = ""
    phone: Optional[str] = ""
    relationship: Optional[str] = ""


class Achievement(BaseModel):
    name: str
    date: Optional[str] = ""
    description: Optional[str] = ""


class Leadership(BaseModel):
    organization: str
    position: str
    start_date: Optional[str] = ""
    end_date: Optional[str] = ""
    description: Optional[str] = ""


class Extracurricular(BaseModel):
    organization: str
    role: str
    description: Optional[str] = ""


class Membership(BaseModel):
    organization: str
    role: Optional[str] = ""
    date: Optional[str] = ""


class Patent(BaseModel):
    title: str
    patent_number: str
    date: Optional[str] = ""
    description: Optional[str] = ""
    url: Optional[str] = ""


class Training(BaseModel):
    name: str
    organization: str
    date: Optional[str] = ""
    description: Optional[str] = ""


class Workshop(BaseModel):
    name: str
    organization: str
    date: Optional[str] = ""
    description: Optional[str] = ""


class Course(BaseModel):
    name: str
    institution: str
    date: Optional[str] = ""


class Customization(BaseModel):
    font: Optional[str] = "font-sans"
    font_size: Optional[str] = "text-sm"
    primary_color: Optional[str] = ""
    margins: Optional[str] = "p-8"
    line_spacing: Optional[str] = "leading-normal"
    icon_style: Optional[str] = "outline"
    header_style: Optional[str] = "uppercase tracking-wider"
    background_color: Optional[str] = "bg-white"
    border_style: Optional[str] = "border-b-2"
    avatar_shape: Optional[str] = "rounded-full"


class PersonalDetails(BaseModel):
    summary_type: Optional[str] = "Professional Summary"
    skills_display: Optional[str] = "Tags"
    preferred_name: Optional[str] = ""
    professional_title: Optional[str] = ""
    current_position: Optional[str] = ""
    alt_phone: Optional[str] = ""
    address: Optional[str] = ""
    city: Optional[str] = ""
    state: Optional[str] = ""
    country: Optional[str] = ""
    postal_code: Optional[str] = ""
    nationality: Optional[str] = ""
    date_of_birth: Optional[str] = ""
    gender: Optional[str] = ""
    marital_status: Optional[str] = ""
    driving_license: Optional[str] = ""
    visa_status: Optional[str] = ""
    work_authorization: Optional[str] = ""
    references_available: Optional[bool] = False


class SocialLinks(BaseModel):
    github: Optional[str] = ""
    portfolio: Optional[str] = ""
    personal_website: Optional[str] = ""
    behance: Optional[str] = ""
    dribbble: Optional[str] = ""
    stack_overflow: Optional[str] = ""
    medium: Optional[str] = ""
    twitter: Optional[str] = ""
    facebook: Optional[str] = ""
    instagram: Optional[str] = ""
    youtube: Optional[str] = ""
    skype: Optional[str] = ""
    telegram: Optional[str] = ""
    whatsapp: Optional[str] = ""
    qr_code: Optional[str] = ""


class ResumeBase(BaseModel):
    full_name: str
    email: str
    phone: Optional[str] = ""
    location: Optional[str] = ""
    linkedin: Optional[str] = ""
    website: Optional[str] = ""
    summary: Optional[str] = ""
    experience: Optional[List[WorkExperience]] = []
    education: Optional[List[Education]] = []
    skills: Optional[List[SkillItem]] = []
    projects: Optional[List[Project]] = []
    certifications: Optional[List[Certification]] = []
    licenses: Optional[List[License]] = []
    awards: Optional[List[Award]] = []
    publications: Optional[List[Publication]] = []
    research: Optional[List[Research]] = []
    conferences: Optional[List[Conference]] = []
    volunteer: Optional[List[Volunteer]] = []
    internships: Optional[List[WorkExperience]] = []
    languages: Optional[List[Language]] = []
    interests: Optional[List[Interest]] = []
    hobbies: Optional[List[Hobby]] = []
    references: Optional[List[Reference]] = []
    achievements: Optional[List[Achievement]] = []
    leadership: Optional[List[Leadership]] = []
    extracurricular: Optional[List[Extracurricular]] = []
    memberships: Optional[List[Membership]] = []
    patents: Optional[List[Patent]] = []
    training: Optional[List[Training]] = []
    workshops: Optional[List[Workshop]] = []
    courses: Optional[List[Course]] = []
    template: Optional[str] = "modern"
    photo_url: Optional[str] = None
    personal_details: Optional[PersonalDetails] = None
    social_links: Optional[SocialLinks] = None
    customization: Optional[Customization] = None


class ResumeCreate(ResumeBase):
    pass


class ResumeUpdate(ResumeCreate):
    pass


class ResumeResponse(BaseModel):
    id: int
    full_name: str
    email: str
    phone: Optional[str]
    location: Optional[str]
    linkedin: Optional[str]
    website: Optional[str]
    summary: Optional[str]
    experience: Optional[List[dict]]
    education: Optional[List[dict]]
    skills: Optional[List[dict]]
    projects: Optional[List[dict]]
    certifications: Optional[List[dict]]
    licenses: Optional[List[dict]]
    awards: Optional[List[dict]]
    publications: Optional[List[dict]]
    research: Optional[List[dict]]
    conferences: Optional[List[dict]]
    volunteer: Optional[List[dict]]
    internships: Optional[List[dict]]
    languages: Optional[List[dict]]
    interests: Optional[List[dict]]
    hobbies: Optional[List[dict]]
    references: Optional[List[dict]]
    achievements: Optional[List[dict]]
    leadership: Optional[List[dict]]
    extracurricular: Optional[List[dict]]
    memberships: Optional[List[dict]]
    patents: Optional[List[dict]]
    training: Optional[List[dict]]
    workshops: Optional[List[dict]]
    courses: Optional[List[dict]]
    template: str
    photo_url: Optional[str]
    personal_details: Optional[dict]
    social_links: Optional[dict]
    customization: Optional[dict]
    views: int
    downloads: int
    is_archived: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True


class UserBase(BaseModel):
    email: EmailStr
    full_name: Optional[str] = None


class UserCreate(UserBase):
    username: Optional[str] = None
    password: str
    confirm_password: Optional[str] = None
    accept_terms: Optional[bool] = True


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(UserBase):
    id: int
    username: Optional[str] = None
    avatar_url: Optional[str] = None
    is_active: int
    is_verified: int
    provider: str
    google_id: Optional[str] = None
    github_id: Optional[str] = None
    facebook_id: Optional[str] = None
    apple_id: Optional[str] = None
    role: str
    status: str
    last_login: Optional[datetime] = None
    favorite_templates: Optional[List[str]] = []
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    refresh_token: Optional[str] = None
    token_type: str = "bearer"


class RefreshTokenRequest(BaseModel):
    refresh_token: str


class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str


class PasswordChange(BaseModel):
    old_password: str
    new_password: str


class JobApplicationBase(BaseModel):
    company: str
    position: str
    status: Optional[str] = "Applied"
    date_applied: Optional[str] = None
    notes: Optional[str] = None


class JobApplicationCreate(JobApplicationBase):
    pass


class JobApplicationResponse(JobApplicationBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

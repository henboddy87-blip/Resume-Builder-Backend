from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from typing import List
from io import BytesIO

from app.database import get_db
from app.models import Resume
from app.schemas import ResumeCreate, ResumeUpdate, ResumeResponse
from app.pdf_generator import generate_resume_pdf

router = APIRouter()


def get_resume_or_404(resume_id: int, db: Session) -> Resume:
    resume = db.query(Resume).filter(Resume.id == resume_id).first()
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    return resume


@router.post("/", response_model=ResumeResponse, status_code=status.HTTP_201_CREATED)
def create_resume(payload: ResumeCreate, db: Session = Depends(get_db)):
    data = payload.model_dump()
    # Serialize nested models to dicts
    data["experience"] = [e.model_dump() if hasattr(e, "model_dump") else e for e in (data.get("experience") or [])]
    data["education"] = [e.model_dump() if hasattr(e, "model_dump") else e for e in (data.get("education") or [])]
    data["projects"] = [p.model_dump() if hasattr(p, "model_dump") else p for p in (data.get("projects") or [])]
    data["certifications"] = [c.model_dump() if hasattr(c, "model_dump") else c for c in (data.get("certifications") or [])]
    data["licenses"] = [l.model_dump() if hasattr(l, "model_dump") else l for l in (data.get("licenses") or [])]
    data["awards"] = [a.model_dump() if hasattr(a, "model_dump") else a for a in (data.get("awards") or [])]
    data["publications"] = [p.model_dump() if hasattr(p, "model_dump") else p for p in (data.get("publications") or [])]
    data["research"] = [r.model_dump() if hasattr(r, "model_dump") else r for r in (data.get("research") or [])]
    data["conferences"] = [c.model_dump() if hasattr(c, "model_dump") else c for c in (data.get("conferences") or [])]
    data["volunteer"] = [v.model_dump() if hasattr(v, "model_dump") else v for v in (data.get("volunteer") or [])]
    data["internships"] = [i.model_dump() if hasattr(i, "model_dump") else i for i in (data.get("internships") or [])]
    data["languages"] = [lang.model_dump() if hasattr(lang, "model_dump") else lang for lang in (data.get("languages") or [])]
    data["interests"] = [interest.model_dump() if hasattr(interest, "model_dump") else interest for interest in (data.get("interests") or [])]
    data["hobbies"] = [hobby.model_dump() if hasattr(hobby, "model_dump") else hobby for hobby in (data.get("hobbies") or [])]
    data["references"] = [ref.model_dump() if hasattr(ref, "model_dump") else ref for ref in (data.get("references") or [])]
    data["achievements"] = [a.model_dump() if hasattr(a, "model_dump") else a for a in (data.get("achievements") or [])]
    data["leadership"] = [l.model_dump() if hasattr(l, "model_dump") else l for l in (data.get("leadership") or [])]
    data["extracurricular"] = [e.model_dump() if hasattr(e, "model_dump") else e for e in (data.get("extracurricular") or [])]
    data["memberships"] = [m.model_dump() if hasattr(m, "model_dump") else m for m in (data.get("memberships") or [])]
    data["patents"] = [p.model_dump() if hasattr(p, "model_dump") else p for p in (data.get("patents") or [])]
    data["training"] = [t.model_dump() if hasattr(t, "model_dump") else t for t in (data.get("training") or [])]
    data["workshops"] = [w.model_dump() if hasattr(w, "model_dump") else w for w in (data.get("workshops") or [])]
    data["courses"] = [c.model_dump() if hasattr(c, "model_dump") else c for c in (data.get("courses") or [])]
    data["skills"] = [s.model_dump() if hasattr(s, "model_dump") else s for s in (data.get("skills") or [])]
    if hasattr(payload.personal_details, "model_dump"):
        data["personal_details"] = payload.personal_details.model_dump()
    elif data.get("personal_details") is None:
        data["personal_details"] = {}
        
    if hasattr(payload.social_links, "model_dump"):
        data["social_links"] = payload.social_links.model_dump()
    elif data.get("social_links") is None:
        data["social_links"] = {}

    if hasattr(payload.customization, "model_dump"):
        data["customization"] = payload.customization.model_dump()
    elif data.get("customization") is None:
        data["customization"] = {}

    resume = Resume(**data)
    db.add(resume)
    db.commit()
    db.refresh(resume)
    return resume


@router.get("/", response_model=List[ResumeResponse])
def list_resumes(db: Session = Depends(get_db)):
    return db.query(Resume).order_by(Resume.created_at.desc()).all()


@router.get("/{resume_id}", response_model=ResumeResponse)
def get_resume(resume_id: int, db: Session = Depends(get_db)):
    resume = get_resume_or_404(resume_id, db)
    resume.views += 1
    db.commit()
    db.refresh(resume)
    return resume


@router.put("/{resume_id}", response_model=ResumeResponse)
def update_resume(resume_id: int, payload: ResumeUpdate, db: Session = Depends(get_db)):
    resume = get_resume_or_404(resume_id, db)
    data = payload.model_dump()
    data["experience"] = [e.model_dump() if hasattr(e, "model_dump") else e for e in (data.get("experience") or [])]
    data["education"] = [e.model_dump() if hasattr(e, "model_dump") else e for e in (data.get("education") or [])]
    data["projects"] = [p.model_dump() if hasattr(p, "model_dump") else p for p in (data.get("projects") or [])]
    data["certifications"] = [c.model_dump() if hasattr(c, "model_dump") else c for c in (data.get("certifications") or [])]
    data["licenses"] = [l.model_dump() if hasattr(l, "model_dump") else l for l in (data.get("licenses") or [])]
    data["awards"] = [a.model_dump() if hasattr(a, "model_dump") else a for a in (data.get("awards") or [])]
    data["publications"] = [p.model_dump() if hasattr(p, "model_dump") else p for p in (data.get("publications") or [])]
    data["research"] = [r.model_dump() if hasattr(r, "model_dump") else r for r in (data.get("research") or [])]
    data["conferences"] = [c.model_dump() if hasattr(c, "model_dump") else c for c in (data.get("conferences") or [])]
    data["volunteer"] = [v.model_dump() if hasattr(v, "model_dump") else v for v in (data.get("volunteer") or [])]
    data["internships"] = [i.model_dump() if hasattr(i, "model_dump") else i for i in (data.get("internships") or [])]
    data["languages"] = [lang.model_dump() if hasattr(lang, "model_dump") else lang for lang in (data.get("languages") or [])]
    data["interests"] = [interest.model_dump() if hasattr(interest, "model_dump") else interest for interest in (data.get("interests") or [])]
    data["hobbies"] = [hobby.model_dump() if hasattr(hobby, "model_dump") else hobby for hobby in (data.get("hobbies") or [])]
    data["references"] = [ref.model_dump() if hasattr(ref, "model_dump") else ref for ref in (data.get("references") or [])]
    data["achievements"] = [a.model_dump() if hasattr(a, "model_dump") else a for a in (data.get("achievements") or [])]
    data["leadership"] = [l.model_dump() if hasattr(l, "model_dump") else l for l in (data.get("leadership") or [])]
    data["extracurricular"] = [e.model_dump() if hasattr(e, "model_dump") else e for e in (data.get("extracurricular") or [])]
    data["memberships"] = [m.model_dump() if hasattr(m, "model_dump") else m for m in (data.get("memberships") or [])]
    data["patents"] = [p.model_dump() if hasattr(p, "model_dump") else p for p in (data.get("patents") or [])]
    data["training"] = [t.model_dump() if hasattr(t, "model_dump") else t for t in (data.get("training") or [])]
    data["workshops"] = [w.model_dump() if hasattr(w, "model_dump") else w for w in (data.get("workshops") or [])]
    data["courses"] = [c.model_dump() if hasattr(c, "model_dump") else c for c in (data.get("courses") or [])]
    data["skills"] = [s.model_dump() if hasattr(s, "model_dump") else s for s in (data.get("skills") or [])]
    if hasattr(payload.personal_details, "model_dump"):
        data["personal_details"] = payload.personal_details.model_dump()
    elif data.get("personal_details") is None:
        data["personal_details"] = {}
        
    if hasattr(payload.social_links, "model_dump"):
        data["social_links"] = payload.social_links.model_dump()
    elif data.get("social_links") is None:
        data["social_links"] = {}

    if hasattr(payload.customization, "model_dump"):
        data["customization"] = payload.customization.model_dump()
    elif data.get("customization") is None:
        data["customization"] = {}

    for key, value in data.items():
        setattr(resume, key, value)
    db.commit()
    db.refresh(resume)
    return resume


@router.delete("/{resume_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_resume(resume_id: int, db: Session = Depends(get_db)):
    resume = get_resume_or_404(resume_id, db)
    db.delete(resume)
    db.commit()


@router.get("/{resume_id}/download")
def download_resume_pdf(resume_id: int, db: Session = Depends(get_db)):
    resume = get_resume_or_404(resume_id, db)
    resume.downloads += 1
    db.commit()

    resume_dict = {
        "full_name": resume.full_name,
        "email": resume.email,
        "phone": resume.phone or "",
        "location": resume.location or "",
        "linkedin": resume.linkedin or "",
        "website": resume.website or "",
        "summary": resume.summary or "",
        "experience": resume.experience or [],
        "education": resume.education or [],
        "skills": resume.skills or [],
        "projects": resume.projects or [],
        "certifications": resume.certifications or [],
        "licenses": resume.licenses or [],
        "awards": resume.awards or [],
        "publications": resume.publications or [],
        "research": resume.research or [],
        "conferences": resume.conferences or [],
        "volunteer": resume.volunteer or [],
        "internships": resume.internships or [],
        "languages": resume.languages or [],
        "interests": resume.interests or [],
        "hobbies": resume.hobbies or [],
        "references": resume.references or [],
        "achievements": resume.achievements or [],
        "leadership": resume.leadership or [],
        "extracurricular": resume.extracurricular or [],
        "memberships": resume.memberships or [],
        "patents": resume.patents or [],
        "training": resume.training or [],
        "workshops": resume.workshops or [],
        "courses": resume.courses or [],
        "template": resume.template or "modern",
        "customization": resume.customization or {},
    }

    pdf_bytes = generate_resume_pdf(resume_dict)
    filename = f"resume_{resume.full_name.replace(' ', '_')}.pdf"

    return StreamingResponse(
        BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@router.post("/{resume_id}/duplicate", response_model=ResumeResponse)
def duplicate_resume(resume_id: int, db: Session = Depends(get_db)):
    original = get_resume_or_404(resume_id, db)
    new_resume = Resume(
        user_id=original.user_id,
        full_name=original.full_name + " (Copy)",
        email=original.email,
        phone=original.phone,
        location=original.location,
        linkedin=original.linkedin,
        website=original.website,
        summary=original.summary,
        experience=original.experience,
        education=original.education,
        skills=original.skills,
        projects=original.projects,
        certifications=original.certifications,
        licenses=original.licenses,
        awards=original.awards,
        publications=original.publications,
        research=original.research,
        conferences=original.conferences,
        volunteer=original.volunteer,
        internships=original.internships,
        languages=original.languages,
        interests=original.interests,
        hobbies=original.hobbies,
        references=original.references,
        achievements=original.achievements,
        leadership=original.leadership,
        extracurricular=original.extracurricular,
        memberships=original.memberships,
        patents=original.patents,
        training=original.training,
        workshops=original.workshops,
        courses=original.courses,
        template=original.template,
        customization=original.customization,
        photo_url=original.photo_url,
        personal_details=original.personal_details,
        social_links=original.social_links,
        views=0,
        downloads=0,
        is_archived=0
    )
    db.add(new_resume)
    db.commit()
    db.refresh(new_resume)
    return new_resume


@router.put("/{resume_id}/archive", response_model=ResumeResponse)
def archive_resume(resume_id: int, db: Session = Depends(get_db)):
    resume = get_resume_or_404(resume_id, db)
    resume.is_archived = 1 if resume.is_archived == 0 else 0
    db.commit()
    db.refresh(resume)
    return resume

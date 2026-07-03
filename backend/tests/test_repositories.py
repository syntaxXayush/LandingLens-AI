import pytest
from app.database.repositories.analysis import AnalysisRepository
from app.database.repositories.settings import SettingsRepository
from app.database.repositories.evidence import EvidenceRepository
from app.database.models.analysis import Analysis

@pytest.mark.asyncio
async def test_analysis_repository_create_and_read(db_session):
    repo = AnalysisRepository(db_session)
    
    # Repositories do not commit
    analysis = await repo.create({
        "public_id": "an_test",
        "ad_type": "google",
        "ad_copy": "Test ad copy",
        "landing_url": "https://example.com"
    })
    
    assert analysis.id is not None
    assert analysis.public_id == "an_test"
    
    # We must be able to read it back from the flush
    fetched = await repo.get_by_public_id("an_test")
    assert fetched is not None
    assert fetched.ad_type == "google"

@pytest.mark.asyncio
async def test_settings_repository_get_or_create(db_session):
    repo = SettingsRepository(db_session)
    
    # First call should create
    settings = await repo.get_or_create()
    assert settings.workspace_name == "My Workspace"
    
    # Update and second call should retrieve
    await repo.update(settings, {"workspace_name": "New Name"})
    
    settings_again = await repo.get_or_create()
    assert settings_again.workspace_name == "New Name"
    assert settings_again.id == settings.id

@pytest.mark.asyncio
async def test_evidence_repository_bulk_create(db_session):
    analysis_repo = AnalysisRepository(db_session)
    analysis = await analysis_repo.create({
        "public_id": "an_test_2",
        "ad_type": "google",
        "ad_copy": "Test",
        "landing_url": "https://example.com"
    })
    
    repo = EvidenceRepository(db_session)
    items = [
        {
            "analysis_id": analysis.id,
            "public_id": "ev_1",
            "priority": "high",
            "title": "Title 1",
            "problem": "Prob",
            "evidence": "Evid",
            "impact": "Imp",
            "recommendation": "Rec",
            "confidence": 90
        },
        {
            "analysis_id": analysis.id,
            "public_id": "ev_2",
            "priority": "low",
            "title": "Title 2",
            "problem": "Prob",
            "evidence": "Evid",
            "impact": "Imp",
            "recommendation": "Rec",
            "confidence": 80
        }
    ]
    
    created = await repo.bulk_create(items)
    assert len(created) == 2
    
    # Test counting
    count = await repo.count_high_priority_for_analysis(analysis.id)
    assert count == 1

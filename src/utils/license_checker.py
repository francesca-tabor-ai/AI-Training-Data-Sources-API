"""
License Compatibility Checker
Checks if a dataset license is compatible with user's use case
"""

from src.models.dataset import Dataset, LicenseCheckResponse, LicenseType


def check_license_compatibility(
    dataset: Dataset,
    use_case: str,
    modification_needed: bool = False,
    redistribution_needed: bool = False
) -> LicenseCheckResponse:
    """
    Check if dataset license allows the intended use
    
    This is your UNIQUE FEATURE - helping users avoid legal issues!
    """
    license = dataset.license
    warnings = []
    requirements = []
    compatible = True
    
    # Check commercial use
    if use_case.lower() == "commercial":
        if not license.commercial_use:
            compatible = False
            warnings.append("This dataset does NOT allow commercial use")
        else:
            requirements.append("✓ Commercial use is allowed")
    
    # Check attribution
    if license.attribution_required:
        requirements.append("⚠️  Attribution REQUIRED - you must credit the dataset creators")
    
    # Check modifications
    if modification_needed:
        if not license.modifications_allowed:
            compatible = False
            warnings.append("This dataset does NOT allow modifications")
        else:
            requirements.append("✓ Modifications are allowed")
            
            if license.share_alike:
                requirements.append("⚠️  Share-alike - modified versions must use same license")
    
    # Check redistribution
    if redistribution_needed:
        if license.type in [LicenseType.PROPRIETARY, LicenseType.CUSTOM]:
            warnings.append("⚠️  Redistribution may be restricted - check license carefully")
    
    # Additional restrictions
    if license.restrictions:
        for restriction in license.restrictions:
            warnings.append(f"⚠️  Restriction: {restriction}")
    
    # Generate explanation
    if compatible:
        explanation = f"✅ This dataset's {license.name} license IS compatible with your use case ({use_case})."
    else:
        explanation = f"❌ This dataset's {license.name} license is NOT compatible with your use case ({use_case})."
    
    if requirements:
        explanation += " Requirements: " + ", ".join(requirements)
    
    return LicenseCheckResponse(
        dataset_id=dataset.id,
        dataset_name=dataset.name,
        license_type=license.type.value,
        compatible=compatible,
        warnings=warnings,
        requirements=requirements,
        explanation=explanation
    )

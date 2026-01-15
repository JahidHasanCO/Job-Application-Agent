import json
import re
from typing import List, Dict, Any


def extract_jobs_from_text(text: str) -> List[Dict[str, Any]]:
    """
    Extract job listings from agent output text.
    
    Looks for <JOBS>...</JOBS> markers containing JSON array of job objects.
    
    Args:
        text: Raw text output from the agent
        
    Returns:
        List of job dictionaries, or empty list if parsing fails
    """
    if not text:
        return []
    
    pattern = r"<JOBS>\s*(?:```[\w-]*\s*)?(\[.*?\])\s*(?:```)?\s*</JOBS>"
    m = re.search(pattern, text, flags=re.S | re.I)
    
    if not m:
        return []
    
    raw = m.group(1).strip().strip("`").strip()
    
    try:
        obj = json.loads(raw)
        return obj if isinstance(obj, list) else []
    except Exception:
        try:
            # Try salvaging single quotes to double quotes
            salvaged = re.sub(r"(?<!\\)'", '"', raw)
            obj = json.loads(salvaged)
            return obj if isinstance(obj, list) else []
        except Exception:
            return []


def normalize_jobs(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Normalize and validate job listing data.
    
    Ensures consistent field names and structure. Limits to first 5 items.
    
    Args:
        items: List of raw job dictionaries from agent
        
    Returns:
        List of normalized job dictionaries with standardized fields
    """
    normed = []
    
    for it in items:
        if not isinstance(it, dict):
            continue
        
        # Case-insensitive key mapping
        lower_map = {str(k).strip().lower(): it[k] for k in it.keys()}
        
        company = str(lower_map.get("company", "") or "").strip()
        title = str(lower_map.get("title", "") or "").strip()
        location = str(lower_map.get("location", "") or "").strip()
        link = str(lower_map.get("link", "") or "").strip()
        why_fit = str(lower_map.get("why_fit", lower_map.get("good match", "")) or "").strip()
        
        # Skip if no link provided
        if not link:
            continue
        
        normed.append({
            "company": company or "—",
            "title": title or "—",
            "location": location or "—",
            "link": link,
            "Good Match": "Yes" if why_fit else "—",
        })
    
    return normed[:5]

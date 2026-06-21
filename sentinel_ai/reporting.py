# sentinel_ai/reporting.py

def build_markdown_report(result):

    fusion = result["agents"]["fusion"]

    report = f"""
# SentinelAI Mission Report

## Risk Level
{fusion['risk_level']}

## Threat Score
{fusion['threat_score']}

## Summary
{fusion['summary']}

## Recommended Action
{fusion['recommended_action']}
"""

    return report
import logging
import json
from typing import List, Dict
from openai import OpenAI
from utils.config import OPENAI_API_KEY

logger = logging.getLogger(__name__)

class OpenAIService:
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)

    def fix_typos(self, text: str) -> str:
        """Fix typos in text without altering meaning or structure."""
        try:
            prompt = """You are a professional proofreader. Your task is to correct ONLY typing mistakes, typos, punctuation errors, and spacing issues in the following text.

IMPORTANT RULES:
- Do NOT paraphrase, summarize, or change the meaning
- Do NOT alter the structure or order of content
- Do NOT add or remove sentences
- ONLY fix obvious typos, spelling errors, punctuation, and spacing
- Preserve the original tone and style
- If the text is already correct, return it unchanged

Text to correct:"""

            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": text}
                ],
                temperature=0.1,
                max_tokens=4000
            )

            corrected_text = response.choices[0].message.content.strip()
            logger.info(f"Corrected text length: {len(corrected_text)} (original: {len(text)})")
            return corrected_text

        except Exception as e:
            logger.error(f"Error fixing typos: {e}")
            return text  # Return original text on error

    def generate_html_with_openai(self, articles: List[Dict]) -> str:
        """Generate responsive newspaper-style HTML layout."""
        try:
            articles_json = json.dumps(articles, indent=2)

            prompt = f"""You are a front-end web developer. Generate a clean, responsive HTML newspaper layout using the following articles.

Requirements:
- Multi-column layout (2 columns on desktop, 1 column on mobile)
- Each article in <article> tag with <h2> for title and <p> for content
- Include <img> tag ONLY if "image" field is provided and not null, otherwise skip image entirely
- Add proper <header> with newspaper title, edition info, and current date
- Add simple <footer> with copyright info
- Use semantic HTML5 with inline CSS for styling
- Make it fully responsive
- Use a clean, professional newspaper design
- Ensure proper typography and spacing
- Handle articles without images gracefully (no placeholder images)

Articles data:
{articles_json}

Return ONLY the complete HTML document, no explanations."""

            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=8000
            )

            html_content = response.choices[0].message.content.strip()

            # Clean up the response (remove code block markers if present)
            if html_content.startswith("```html"):
                html_content = html_content[7:]
            if html_content.startswith("```"):
                html_content = html_content[3:]
            if html_content.endswith("```"):
                html_content = html_content[:-3]

            logger.info("Generated HTML newspaper layout")
            return html_content.strip()

        except Exception as e:
            logger.error(f"Error generating HTML: {e}")
            raise
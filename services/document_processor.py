import logging
from typing import List, Dict, Optional
from docx import Document
from docx.document import Document as DocumentType
from docx.shape import InlineShape
from PIL import Image
import io
import os
import base64

logger = logging.getLogger(__name__)

class DocumentProcessor:
    def __init__(self, static_dir: str = "static"):
        self.static_dir = static_dir
        os.makedirs(static_dir, exist_ok=True)

    def process_docx(self, file_content: bytes) -> List[Dict]:
        """Extract text and images from .docx file, maintaining article-image mapping."""
        try:
            doc = Document(io.BytesIO(file_content))
            articles = []
            current_article = {"title": "", "content": "", "image": None}
            image_counter = 1

            logger.info(f"Processing document with {len(doc.paragraphs)} paragraphs")

            for para in doc.paragraphs:
                text = para.text.strip()

                if not text:
                    continue

                # Check if this paragraph contains images
                image_path = self._extract_images_from_paragraph(para, image_counter)
                if image_path:
                    current_article["image"] = image_path
                    image_counter += 1

                # Determine if this is likely a title (heuristic: short, bold, or first non-empty paragraph)
                if self._is_likely_title(para, text):
                    # If we have a current article, save it
                    if current_article["title"] or current_article["content"]:
                        articles.append(current_article.copy())

                    # Start new article
                    current_article = {"title": text, "content": "", "image": None}
                else:
                    # Add to content
                    if current_article["content"]:
                        current_article["content"] += "\n\n"
                    current_article["content"] += text

            # Don't forget the last article
            if current_article["title"] or current_article["content"]:
                articles.append(current_article)

            # Also check for images in the document's inline shapes
            for rel in doc.part.rels.values():
                if "image" in rel.target_ref:
                    try:
                        image_data = rel.target_part.blob
                        image_filename = f"image_{image_counter}.jpg"
                        image_path = os.path.join(self.static_dir, image_filename)

                        with open(image_path, "wb") as img_file:
                            img_file.write(image_data)

                        # Assign to first article without image
                        for article in articles:
                            if not article["image"]:
                                article["image"] = image_filename
                                break

                        image_counter += 1
                    except Exception as e:
                        logger.warning(f"Failed to extract image: {e}")

            logger.info(f"Extracted {len(articles)} articles")
            return articles

        except Exception as e:
            logger.error(f"Error processing document: {e}")
            raise

    def _extract_images_from_paragraph(self, paragraph, image_counter: int) -> Optional[str]:
        """Extract images from a paragraph's inline shapes."""
        try:
            for run in paragraph.runs:
                for inline_shape in run.element.xpath('.//w:drawing//a:blip'):
                    embed_id = inline_shape.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
                    if embed_id:
                        image_part = paragraph.part.related_parts[embed_id]
                        image_data = image_part.blob

                        # Save image to static directory
                        image_filename = f"image_{image_counter}.jpg"
                        image_path = os.path.join(self.static_dir, image_filename)

                        with open(image_path, "wb") as img_file:
                            img_file.write(image_data)

                        return image_filename

        except Exception as e:
            logger.warning(f"Error extracting images from paragraph: {e}")

        return None

    def _is_likely_title(self, paragraph, text: str) -> bool:
        """Heuristic to determine if a paragraph is likely a title."""
        # Check if paragraph is bold
        try:
            for run in paragraph.runs:
                if run.bold:
                    return True
        except:
            pass

        # Check length (titles are usually shorter)
        if len(text) < 100 and len(text.split()) <= 15:
            # Check if it looks like a headline (capital letters, etc.)
            if text.isupper() or text.istitle():
                return True

            # Check for common headline patterns
            if any(word in text.lower() for word in ['breaking', 'news', 'update', 'alert']):
                return True

        return False
import os
from openai import OpenAI

class OpenAIService:
    def __init__(self, model: str = "gpt-3.5-turbo"):
        # The client automatically picks up OPENAI_API_KEY from environment
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = model

    def _call_api(self, system_prompt: str, user_content: str):
        """Internal method to handle the OpenAI API call."""
        if not os.getenv("OPENAI_API_KEY"):
            raise ValueError("OPENAI_API_KEY not set in environment.")

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_content}
                ]
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            # Log the error (in a real app) and return a helpful message
            print(f"OpenAI API Error: {e}")
            return f"AI Service Error: Could not process request. {e}"

    # --- AI Usage Functions ---

    def rewrite_content(self, element_type: str, content: str, keyword: str = None) -> str:
        """Rewrites a title, heading, or paragraph."""
        keyword_prompt = f"Target keyword: '{keyword}'. " if keyword else ""
        system_prompt = (
            f"You are an expert SEO copywriter. Rewrite the following {element_type} to be highly engaging, "
            f"SEO-optimized, and natural. {keyword_prompt}Only return the new, rewritten {element_type} text."
        )
        return self._call_api(system_prompt, content)

    def generate_meta_tag(self, tag_type: str, page_content: str, keyword: str) -> str:
        """Generates an optimized title or meta description."""
        system_prompt = (
            f"You are a meta tag generation specialist. Based on the content provided, generate a compelling and SEO-optimized "
            f"<{tag_type}> tag. The target keyword is '{keyword}'. For <title>, keep it under 60 characters. For <meta description>, keep it under 160 characters. "
            f"Only return the suggested text for the {tag_type}."
        )
        return self._call_api(system_prompt, page_content)

    def summarize_competitor_page(self, page_data: str) -> str:
        """Summarizes competitor page elements for analysis."""
        system_prompt = (
            "You are an SEO Analyst. Summarize the following competitor's key page elements (Title, main headings, and overall theme) "
            "in **three** concise, informative bullet points."
        )
        return self._call_api(system_prompt, page_data)
    
    def suggest_alt_text(self, image_context: str, keyword: str = None) -> str:
        """Suggests optimized alt text for an image/video."""
        keyword_prompt = f"Include the keyword '{keyword}'. " if keyword else ""
        system_prompt = (
            "You are an accessibility and SEO expert. Write a descriptive, relevant, and SEO-friendly alt attribute "
            f"based on the image context. {keyword_prompt}Keep it concise. Only return the suggested alt text."
        )
        return self._call_api(system_prompt, image_context)
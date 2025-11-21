class double_check:
    def build_prompt(self, user_consent: str):
        # Read the true consent from script/consent-script.txt
        with open("script/consent-script.txt", "r") as f:
            true_consent = f.read().strip()
        
        # Read the template prompt from prompt/consent_confirmation_prompt.txt
        with open("prompt/consent_confirmation_prompt.txt", "r") as f:
            template = f.read()

        # Fill in the placeholders with actual values
        prompt_filled = template.replace("{user-consent}", user_consent).replace("{true-consent}", true_consent)

        return prompt_filled

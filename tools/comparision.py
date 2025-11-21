import string

class comparision_of_consent:
    def comparing_similarity(self, asr_text):
        # Read the consent script from file
        try:
            with open("script/consent-script.txt", "r") as file:
                script_text = file.read()
        except Exception:
            return False

        # Function to remove punctuation from a string
        def remove_punctuation(text):
            return text.translate(str.maketrans('', '', string.punctuation))

        # Remove punctuations from both script_text and asr_text before processing
        script_text = remove_punctuation(script_text)
        asr_text = remove_punctuation(asr_text)

        # Simple WER calculation function
        def wer(ref, hyp):
            ref_words = ref.strip().split()
            hyp_words = hyp.strip().split()
            # Create matrix
            d = [[0] * (len(hyp_words)+1) for _ in range(len(ref_words)+1)]
            for i in range(len(ref_words)+1):
                d[i][0] = i
            for j in range(len(hyp_words)+1):
                d[0][j] = j
            for i in range(1, len(ref_words)+1):
                for j in range(1, len(hyp_words)+1):
                    if ref_words[i-1] == hyp_words[j-1]:
                        cost = 0
                    else:
                        cost = 1
                    d[i][j] = min(
                        d[i-1][j] + 1,      # deletion
                        d[i][j-1] + 1,      # insertion
                        d[i-1][j-1] + cost  # substitution
                    )
            error = d[len(ref_words)][len(hyp_words)]
            if len(ref_words) == 0:
                return 1.0
            return error / len(ref_words)

        score = wer(script_text, asr_text)
        print(f"the wer score is {score}")
        if score < 0.2: #come up with an accurate threshold
            return True
        else:
            return False

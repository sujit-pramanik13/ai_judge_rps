# judge.py
# Minimal glue code to demonstrate how the AI Judge would be used.
# All reasoning and decision-making is delegated to the prompt.

import json
from prompts import SYSTEM_PROMPT, INSTRUCTION_PROMPT


class AIJudge:
    def __init__(self):
        self.round_number = 1
        self.bomb_used = False

    def judge_move(self, user_input: str):
        """
        Prepares the prompt for the AI Judge.
        In a real setup, this prompt would be sent to an LLM (e.g., Gemini).
        """

        prompt = SYSTEM_PROMPT + INSTRUCTION_PROMPT.format(
            round_number=self.round_number,
            bomb_used=self.bomb_used,
            user_input=user_input
        )

        # ---- IMPORTANT ----
        # We are NOT calling an actual LLM here.
        # This assignment focuses on prompt design, not API integration.
        # The expected AI response would be a JSON object as defined in the prompt.
        # -------------------

        print("==== PROMPT SENT TO AI JUDGE ====\n")
        print(prompt)

        print("\n==== EXPECTED AI RESPONSE (EXAMPLE) ====\n")

        example_response = {
            "round": self.round_number,
            "intent": "rock",
            "move_status": "VALID",
            "user_move": "rock",
            "bot_move": "scissors",
            "round_winner": "USER",
            "reasoning": "The user clearly intended to play rock, which is a valid move. Rock beats scissors.",
            "state_update": {
                "bomb_used": self.bomb_used
            }
        }

        print(json.dumps(example_response, indent=2))

        # Update internal state
        self.bomb_used = example_response["state_update"]["bomb_used"]
        self.round_number += 1


if __name__ == "__main__":
    judge = AIJudge()

    # Sample input for demonstration
    judge.judge_move("I choose rock")

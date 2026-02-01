# AI Judge – Rock Paper Scissors Plus

## Overview
This project implements a prompt-driven AI Judge for a simplified
Rock-Paper-Scissors Plus game. The goal is to evaluate user moves from
free-text input and provide structured, explainable decisions.

The focus of this solution is prompt design and instruction clarity,
not building a full game engine.

## Prompt Design
The solution uses two prompts:
- A **system prompt** that defines the AI’s role as a strict judge and
  clearly specifies the game rules.
- An **instruction prompt** that enforces step-by-step reasoning,
  structured JSON output, and conservative decision-making.

All game logic and rule enforcement are driven by the prompt rather
than hardcoded conditionals.

## Architecture
The design separates concerns into:
- **Intent Understanding:** Interpreting the user's free-text input.
- **Game Logic:** Validating moves and applying rules via prompt instructions.
- **Response Generation:** Producing structured, explainable decisions.

Minimal external state is maintained (round number and bomb usage).

## Failure Cases Considered
- Ambiguous or mixed user inputs.
- Reuse of the bomb move.
- Invalid or unknown moves.
- Empty or unclear inputs.
- Cases where intent cannot be confidently inferred.

## Future Improvements
- Multi-round score tracking.
- Confidence scoring for intent detection.
- Integration with a live LLM API for real-time judging.

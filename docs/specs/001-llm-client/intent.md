# Intent: one LLM client for the whole app

Author: Nadeem (product owner). Status: approved.

## Problem

Almost everything we're going to build talks to an AI model: triage, chat,
answers from the store's documents, and the agents. Right now there's no single
place for the settings or the connection. If every feature sets up its own,
we'll end up with keys in too many places, and switching provider will mean
touching a lot of files.

## Proposed outcome

I want one place for the settings and one client that the whole app uses. If I
want to move from Groq to OpenAI, I should only change it in the `.env` file,
not in the code. This is just the client, not an agent. Later we'll build
several agents on top of it, and the voice agent too, and they should all use
this same client and settings.

## Affected users and systems

Us as developers, every feature that comes after this one (text and voice), and
the Groq and OpenAI APIs.

## Constraints

Groq stays the default because it's free. The app should check the key when it
starts, not when someone first uses an AI feature, and it should only ask for
the key of the provider we picked. Keys must never show up in logs or errors.
Tests have to run without a key and without internet. If a call hangs, it
should give up after 30 seconds.

## Open questions

None for now. When we build voice, its speech settings will go in the same
place.

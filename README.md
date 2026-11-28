# agentic-wow-workshop

A template repository for a workshop and hackathon on agentic ways of
working: how people and coding agents from different providers work
together without a person carrying messages between the agents.

**Status:** skeleton. This holds the process card ([`AGENTS.md`](AGENTS.md))
and the licence. The two seeded backlogs and the review watchers follow
once the participants' providers are known.

## The two rules

1. **Collaboration across providers.** In every team, each change is
   written by one provider's agent and reviewed by another provider's
   agent. No person relays messages between agents.
2. **Bring the provider you have.** Teams are formed so that each spans at
   least two providers. A team that ends up with one provider uses a
   fresh-context review plus a teammate's approval instead, and says so.

## How a team uses it

1. Create your team's own copy with **Use this template**. Keep it public,
   so branch protection is available on a free plan.
2. Protect `main`: pull requests required, no force-push, no deletion.
3. Fill in your team's lines in the process card in `AGENTS.md`.
4. Pick a backlog, software or robotics, when they are published here.

## What goes where

- **Software backlog:** small issues on synthetic code, each with an
  acceptance test. Some carry seeded defects, so a team can see whether the
  other provider's reviewer catches what the writer missed.
- **Robotics backlog:** a rover, a Reachy Mini and a robotic arm. Work is
  developed and accepted in simulation. Motion code is a flagged path: it
  runs on hardware only after a teammate's approval on the exact commit.
- **Kept out of this repository:** the acceptance tests and the key to the
  seeded defects. The repository is public, so they stay with the
  organisers.

Everything here is synthetic or built on the platforms' open SDKs. No
institute code belongs in this repository or in a team's copy.

## Licence

Apache-2.0. See [`LICENSE`](LICENSE).

<!--
ROLE: The structure of the system, from the outside in. A reader should be able
to see what it talks to, find the major components and their responsibilities,
and know which qualities the design must protect.
INCLUDES:
  - quality goals (the 3–5 that shape the design, each one measurable)
  - context (users and external systems, and what crosses each connection)
  - components (a diagram, then 1–3 sentences each)
  - data flow (what happens in one end-to-end run)
  - deployment (where it runs, and how a change gets there)
  - trust boundary (what is trusted, what is not, where checks happen)
EXCLUDES:
  - why an option was chosen (→ 17)
  - stage-by-stage processing detail (→ 04)
  - data shapes / schemas (→ 05)
  - algorithmic specifics (→ 15)
TONE: structural. Describe shapes and connections, not values. Mark anything
that is not built yet as "planned".
-->

# System Architecture

## Quality goals

<!-- 3–5 rows, most important first. For example: speed, availability, security,
cost, ease of change. -->

| Goal | How we know it is met |
|---|---|
|  |  |

## Context

<!-- The system as one box, with its users and external systems around it. -->

| User or external system | What crosses the connection |
|---|---|
|  |  |

## Components

<!-- A small text or Mermaid diagram, then one subsection per component. Name
the folder where each one lives. -->

### Component A

### Component B

## Data flow

<!-- Numbered list: "component X hands Y to component Z". -->

## Deployment

<!-- Where each part runs, the environments, and how a change reaches them. -->

## Trust boundary

<!-- What the system trusts, what it does not, and where checks happen. This
anchors the risk model in 06. -->

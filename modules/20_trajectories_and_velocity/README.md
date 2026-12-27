# Topic 20: Trajectories and RNA velocity

**Status: 1 lesson written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-20-trajectories-and-rna-velocity.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **20** Trajectories and RNA velocity | We kill the cells to measure them. So we see each cell only once. Can we still say in which order things happen, and in which direction? | [Jupyter notebook](20_trajectories_and_velocity.ipynb) | [HTML](20_trajectories_and_velocity.html) |

## How to run them

From the top folder of the repository:

```bash
docker build -t goldstandard/m20-scpy:1.0 modules/20_trajectories_and_velocity
DATA_RW=1 tools/render.sh m20-scpy modules/20_trajectories_and_velocity/20_trajectories_and_velocity.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Mouse pancreas development with spliced and unspliced counts | GEO GSE132188 (scVelo notebooks) | open (GEO) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)

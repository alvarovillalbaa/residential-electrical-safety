# Residential electrical safety

**The household comparison is unresolved.** Denmark reports fewer fire callouts per registered electric or hybrid vehicle across all settings than per other vehicle. The available parking records cannot isolate risk in a private garage, identify charging as the cause or compare motor types. A stationary battery introduces a different exposure. Combining its incident rate with fleet averages would give an unsupported household estimate.

- [EN-08 · What can the available fire records tell us about a residential garage?](studies/EN-08/README.md)

## Reproduce

Run the following offline checks from this repository using CPython 3.12. Each check preserves the original observations.

```sh
python3.12 -B studies/EN-08/run.py --verify
```

The linked reports specify the evidence boundary, input sources and transfer limits.

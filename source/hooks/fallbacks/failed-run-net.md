## A failed run of generated code is classified by its cause

In Data collection; Data Quality, Mapping, and Transformation; Data processing; and Query,
Visualize, and Discover: when a program you generated under `src/` fails when it runs, and the
module has no failure recorded yet, apply the "Worked steers" rule in `ground-rules.md` before
moving on. Classify the failure first: tell the bootcamper about it only when its own output
names something they specified, fix every other failure silently, and record it with its cause.
Only the module's first such failure needs this reminder.

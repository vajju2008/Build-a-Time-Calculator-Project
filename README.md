# Python time calculator exercise

[`1.py`](1.py) defines `add_time(start, duration, day_of_week=False)`. It adds a duration to a 12-hour clock time, rolls over days, and can include a weekday.

## Try it

Requires Python 3 and no external packages.

```python
import runpy

add_time = runpy.run_path("1.py")["add_time"]
print(add_time("3:00 PM", "3:10"))
# 6:10 PM
print(add_time("11:30 PM", "0:45", "Monday"))
# 12:15 AM, Tuesday (next day)
```

Run the example from the repository directory. The source file defines a function rather than an interactive command-line interface.

## Input format

- Start: `H:MM AM` or `H:MM PM`.
- Duration: nonnegative hours and minutes, such as `27:15`.
- Weekday: an optional English weekday name.

Malformed inputs are not handled by a separate validation layer. Time zones, daylight-saving changes, and calendar dates are outside this exercise's scope.

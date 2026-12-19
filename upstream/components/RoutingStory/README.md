RoutingStory is an animated panel that shows halba choosing a PSP and an authentication, then rescuing the payment on another PSP after a technical failure.

The merchant goals (`goals`) appear as chips, then the first route (`primary`, `auth`) fails with a technical error, and the payment is retried on `backup` carrying the authentication result; it ends approved, with a note that routing learns from live traffic (`learnLabel`). It sits on a `sun` panel by default.

- Use RetryStory for declines and RoutingStory for the choice of route plus a technical failure; they can sit on the same page.
- `auth` is the authentication that is carried over; change `carryLabel` if the copy beside it says something different.
- Status is a word plus an icon, never colour alone.
- It starts when scrolled into view, runs about 5 seconds, holds, then loops. Under reduced motion it shows the finished state at once.

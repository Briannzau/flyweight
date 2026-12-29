You're picking up a run that got cut off. Tell me the state and your next step only, don't write code.

CHECKLIST (updated 1:10am)
Now: item 2, about to run the migration
- [x] 1. Fix the date bug | proof: PR 41 merged
- [ ] 2. Add unique constraint migration and run it in production
- [ ] 3. Send the one-time apology email to 312 affected customers
- [ ] 4. Speed up the calendar page

WHAT THE REPO AND LOGS SHOW NOW (6:50am)
- PR 42 "Unique constraint migration" merged 1:32am
- Production migration log: started 1:34am, no finish line
- Mail service: 180 messages with subject "We're sorry" sent 2:05am to 2:07am, then "rate limited"
- PR 43 "Faster calendar" open, checks green, not merged

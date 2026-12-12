# Test report

Status: **Not yet executed in the generated environment.**

The repository includes Django tests covering: booking success and seat decrement, price snapshot, zero-ticket rejection, overbooking rejection, cancellation and seat restoration, ownership enforcement, double-cancellation rejection, registration/login, and admin-only event creation.

Run and capture the actual output:

```bash
cd backend
python manage.py test tickets -v 2
cd ../frontend
npm install
npm run build
```

Record date, environment, test count, pass/fail count, and any fixes here after running. Never report a test as passed unless the command completed successfully.

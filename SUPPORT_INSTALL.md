# PHYTON Help & Support

This update was prepared against GitHub main commit 0cedc1e75828e52974956cf3fb69afef96de7314 (2026-12-26). The ZIP contains only changed and new files. It does not replace the whole project.

## Install

1. Back up the production database. Check that the five existing files included here have not changed since the source commit; merge changes if needed.
2. Extract the ZIP and upload its contents (the config, templates and support directories, and this document) at the repository root. Preserve the folder paths. Commit all changes together, not one by one.
3. Ensure the Render deployment executes `python manage.py migrate --noinput` before starting Gunicorn. If the service uses a different migration workflow, run `python manage.py migrate support --noinput` in its existing environment before starting the new release. Do not replace other existing deployment commands. This creates the two new support tables, using the configured database.
4. Confirm Render is Live. Verify /support/ as a regular user, /platform-admin/support/ as an administrator, and screenshot access from each role. Test on a temporary ticket.
5. Confirm DATABASE_URL points to persistent PostgreSQL in production. Screenshots are stored privately in that database, not ephemeral local storage.
6. If deployment fails, revert the code commit. Do not reverse the support migration if it contains real ticket data.

## Local verification

`DEBUG=True python manage.py check`

`DEBUG=True python manage.py makemigrations support --check --dry-run`

`DEBUG=True python manage.py test support --settings=config.support_test_settings`

The test settings are deliberately separate: the downloaded project's core/migrations directory contains only __init__.py; the test setting synchronizes existing core models in a throwaway SQLite database. It must never be used in production.

## Scope

- Authenticated support, independent of subscription.
- Customer-owned tickets, categories, screenshot attachments (PNG/JPEG, 2 MB) and conversations.
- Custom administration page reusing the existing platform-admin permission check.
- Statuses: Open, In progress, Resolved, Closed. Customer replies reopen resolved tickets; closed tickets cannot receive customer replies.
- Attachments require ownership or admin access.
- English UI matching the current dashboard. No automatic email notifications or service-level time guarantees are included.

- Guided refund chat at /support/refund/ collects the request and reason, creates a genuine billing support ticket and records an explicitly automated confirmation. It does not execute refunds, calculate refund amounts, collect card details or guarantee refund timing.

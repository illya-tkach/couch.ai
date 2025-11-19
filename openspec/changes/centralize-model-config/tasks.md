## 1. Configuration
- [x] 1.1 Add `MODEL_NAME` to `backend/app/config.py` defaulting to `claude-3-sonnet-20240229`.
- [x] 1.2 Update `backend/app/agents/coach.py` to use `settings.MODEL_NAME`.
- [x] 1.3 Update `backend/app/agents/critic.py` to use `settings.MODEL_NAME`.
- [x] 1.4 Update `backend/app/agents/nutritionist.py` to use `settings.MODEL_NAME`.
- [x] 1.5 Update `backend/app/agents/researcher.py` to use `settings.MODEL_NAME`.

## 2. Verification
- [x] 2.1 Restart server and verify the model loads without 404 error.

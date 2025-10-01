# TODO: Implement Check-In/Check-Out APIs

## Steps to Complete

1. **Update Models** ✅  
   - Add `biometric_id` field to `Guard` model in `core_project/core/models.py`.  
   - Change `time_in` and `time_out` in `Attendance` model to `DateTimeField`.  
   - Add location fields: `check_in_lat`, `check_in_lng`, `check_out_lat`, `check_out_lng` to `Attendance` model.

2. **Run Migrations** ✅  
   - Execute `python manage.py makemigrations` in `core_project` directory.  
   - Execute `python manage.py migrate` in `core_project` directory.

3. **Update Views** ✅  
   - Add `check_in_view` function in `core_project/core/views.py` with POST handling, JSON parsing, biometric and location validation, and Attendance update.  
   - Add `check_out_view` function in `core_project/core/views.py` with similar logic for check-out.

4. **Update URLs** ✅  
   - Add URL patterns for `/api/check-in/` and `/api/check-out/` in `core_project/core_project/urls.py`.

5. **Thorough Testing** ✅  
   - Start Django server: `python manage.py runserver` in `core_project`.  
   - Test check-in API with valid data (correct biometric, location within range).  
   - Test check-in API with invalid data (wrong biometric, location out of range, missing fields).  
   - Test check-out API with valid data.  
   - Test check-out API with invalid data (not checked in, etc.).  
   - Verify database records for accurate timestamps, locations, and status.  
   - Ensure records are tamper-proof and real-time.

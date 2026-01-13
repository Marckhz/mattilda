"""
Examples of how to integrate Datadog in different parts of the application.

These examples show where and how to add Datadog tracking.
All code is commented - uncomment when Datadog service is available.
"""

# ============================================================================
# EXAMPLE 1: Tracking Business Metrics in CRUD Operations
# ============================================================================

# In app/crud.py - create_school function:
# 
# def create_school(db: Session, school: schemas.SchoolCreate) -> models.School:
#     from app import datadog
#     
#     # Track business metric
#     datadog.track_business_metric("school.created", tags=["environment:production"])
#     
#     # Track database operation
#     import time
#     start_time = time.time()
#     try:
#         db_school = models.School(**school.model_dump())
#         db.add(db_school)
#         db.commit()
#         db.refresh(db_school)
#         duration = time.time() - start_time
#         datadog.track_database_query("insert", "schools", duration, success=True)
#         return db_school
#     except Exception as e:
#         duration = time.time() - start_time
#         datadog.track_database_query("insert", "schools", duration, success=False)
#         raise


# ============================================================================
# EXAMPLE 2: Using Decorator for Function Tracing
# ============================================================================

# In app/routers/schools.py:
# 
# from app import datadog
# 
# @router.get("/{school_id}")
# @datadog.trace_function("matilda-backend", "get_school")
# def read_school(
#     school_id: int,
#     db: Session = Depends(get_db)
# ):
#     # Function will be automatically traced
#     db_school = crud.get_school(db=db, school_id=school_id)
#     if db_school is None:
#         raise HTTPException(status_code=404, detail="School not found")
#     return db_school


# ============================================================================
# EXAMPLE 3: Manual Tracing with Context Manager
# ============================================================================

# In app/crud.py - get_school_account_status function:
# 
# def get_school_account_status(db: Session, school_id: int) -> schemas.AccountStatusResponse:
#     from app import datadog
#     
#     tracer = datadog.get_tracer()
#     with tracer.trace("business_logic", resource="account_status", span_type="custom") as span:
#         span.set_tag("school_id", school_id)
#         
#         # Your business logic here
#         invoices = db.query(models.Invoice).join(models.Student).filter(
#             models.Student.school_id == school_id
#         ).all()
#         
#         # Track custom metric
#         datadog.track_business_metric("account_status.calculated", 
#                                       tags=[f"school_id:{school_id}"])
#         
#         return result


# ============================================================================
# EXAMPLE 4: Tracking Custom Events
# ============================================================================

# In app/routers/auth.py - login function:
# 
# @router.post("/login", response_model=schemas_auth.Token)
# def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
#     from app import datadog
#     
#     # Track login attempt
#     datadog.track_business_metric("auth.login.attempt", tags=["type:password"])
#     
#     user = auth.authenticate_user(db, form_data.username, form_data.password)
#     if not user:
#         # Track failed login
#         datadog.track_business_metric("auth.login.failed", tags=["type:password"])
#         raise HTTPException(status_code=401, detail="Incorrect username or password")
#     
#     # Track successful login
#     datadog.track_business_metric("auth.login.success", tags=["type:password"])
#     
#     access_token = auth.create_access_token(data={"sub": user.username})
#     return {"access_token": access_token, "token_type": "bearer"}


# ============================================================================
# EXAMPLE 5: Error Tracking
# ============================================================================

# In app/routers/schools.py - create_school function:
# 
# @router.post("/", response_model=schemas.SchoolResponse, status_code=201)
# def create_school(school: schemas.SchoolCreate, db: Session = Depends(get_db)):
#     from app import datadog
#     
#     try:
#         result = crud.create_school(db=db, school=school)
#         return result
#     except Exception as e:
#         # Track error
#         statsd = datadog.get_statsd()
#         statsd.increment("errors.school.creation", tags=[f"error_type:{type(e).__name__}"])
#         
#         # Log to error tracking (if using Datadog APM)
#         tracer = datadog.get_tracer()
#         tracer.set_tags({"error": True, "error.message": str(e)})
#         
#         raise HTTPException(status_code=400, detail=str(e))


# ============================================================================
# EXAMPLE 6: Performance Monitoring
# ============================================================================

# In app/crud.py - get_school_account_status function:
# 
# def get_school_account_status(db: Session, school_id: int) -> schemas.AccountStatusResponse:
#     import time
#     from app import datadog
#     
#     start_time = time.time()
#     
#     # Your business logic
#     result = calculate_account_status(db, school_id)
#     
#     duration = time.time() - start_time
#     
#     # Track performance metric
#     statsd = datadog.get_statsd()
#     statsd.histogram("account_status.calculation.duration", duration * 1000, 
#                      tags=[f"school_id:{school_id}"])
#     
#     # Alert if calculation takes too long
#     if duration > 5.0:  # 5 seconds
#         statsd.increment("account_status.slow_calculation", 
#                         tags=[f"school_id:{school_id}", f"duration:{duration}"])
#     
#     return result

import axios from 'axios';
import type {
  School,
  SchoolCreate,
  SchoolUpdate,
  Student,
  StudentCreate,
  StudentUpdate,
  Invoice,
  InvoiceCreate,
  InvoiceUpdate,
  AccountStatus,
  User,
  UserCreate,
  LoginCredentials,
  TokenResponse
} from '../types';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests if available
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle 401 errors (unauthorized)
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Schools API
export const schoolsApi = {
  /**
   * Get list of schools with pagination.
   * GET /schools?skip=0&limit=100
   */
  getAll: async (skip = 0, limit = 100): Promise<School[]> => {
    const response = await api.get<School[]>('/schools', {
      params: { skip, limit },
    });
    return response.data;
  },

  /**
   * Get a school by ID.
   * GET /schools/{school_id}
   */
  getById: async (id: number): Promise<School> => {
    const response = await api.get<School>(`/schools/${id}`);
    return response.data;
  },

  /**
   * Create a new school.
   * POST /schools
   */
  create: async (data: SchoolCreate): Promise<School> => {
    const response = await api.post<School>('/schools', data);
    return response.data;
  },

  /**
   * Update a school.
   * PUT /schools/{school_id}
   */
  update: async (id: number, data: SchoolUpdate): Promise<School> => {
    const response = await api.put<School>(`/schools/${id}`, data);
    return response.data;
  },

  /**
   * Delete a school.
   * DELETE /schools/{school_id}
   * Returns 204 No Content on success
   */
  delete: async (id: number): Promise<void> => {
    await api.delete(`/schools/${id}`, {
      validateStatus: (status) => status === 204 || status < 500,
    });
  },
};

// Students API
export const studentsApi = {
  /**
   * Get list of students with pagination and optional school filter.
   * GET /students?skip=0&limit=100&school_id={schoolId}
   */
  getAll: async (skip = 0, limit = 100, schoolId?: number): Promise<Student[]> => {
    const response = await api.get<Student[]>('/students', {
      params: { skip, limit, school_id: schoolId },
    });
    return response.data;
  },

  /**
   * Get a student by ID.
   * GET /students/{student_id}
   */
  getById: async (id: number): Promise<Student> => {
    const response = await api.get<Student>(`/students/${id}`);
    return response.data;
  },

  /**
   * Create a new student.
   * POST /students
   */
  create: async (data: StudentCreate): Promise<Student> => {
    const response = await api.post<Student>('/students', data);
    return response.data;
  },

  /**
   * Update a student.
   * PUT /students/{student_id}
   */
  update: async (id: number, data: StudentUpdate): Promise<Student> => {
    const response = await api.put<Student>(`/students/${id}`, data);
    return response.data;
  },

  /**
   * Delete a student.
   * DELETE /students/{student_id}
   * Returns 204 No Content on success
   */
  delete: async (id: number): Promise<void> => {
    await api.delete(`/students/${id}`, {
      validateStatus: (status) => status === 204 || status < 500,
    });
  },
};

// Invoices API
export const invoicesApi = {
  /**
   * Get list of invoices with pagination and optional filters.
   * GET /invoices?skip=0&limit=100&student_id={studentId}&school_id={schoolId}
   */
  getAll: async (
    skip = 0,
    limit = 100,
    studentId?: number,
    schoolId?: number
  ): Promise<Invoice[]> => {
    const response = await api.get<Invoice[]>('/invoices', {
      params: { skip, limit, student_id: studentId, school_id: schoolId },
    });
    return response.data;
  },

  /**
   * Get an invoice by ID.
   * GET /invoices/{invoice_id}
   */
  getById: async (id: number): Promise<Invoice> => {
    const response = await api.get<Invoice>(`/invoices/${id}`);
    return response.data;
  },

  /**
   * Create a new invoice.
   * POST /invoices
   */
  create: async (data: InvoiceCreate): Promise<Invoice> => {
    const response = await api.post<Invoice>('/invoices', data);
    return response.data;
  },

  /**
   * Update an invoice.
   * PUT /invoices/{invoice_id}
   */
  update: async (id: number, data: InvoiceUpdate): Promise<Invoice> => {
    const response = await api.put<Invoice>(`/invoices/${id}`, data);
    return response.data;
  },

  /**
   * Delete an invoice.
   * DELETE /invoices/{invoice_id}
   * Returns 204 No Content on success
   */
  delete: async (id: number): Promise<void> => {
    await api.delete(`/invoices/${id}`, {
      validateStatus: (status) => status === 204 || status < 500,
    });
  },
};

// Account Status API
export const accountStatusApi = {
  /**
   * Get account status for a school.
   * GET /account-status/schools/{school_id}
   */
  getSchoolStatus: async (schoolId: number): Promise<AccountStatus> => {
    const response = await api.get<AccountStatus>(`/account-status/schools/${schoolId}`);
    return response.data;
  },

  /**
   * Get account status for a student.
   * GET /account-status/students/{student_id}
   */
  getStudentStatus: async (studentId: number): Promise<AccountStatus> => {
    const response = await api.get<AccountStatus>(`/account-status/students/${studentId}`);
    return response.data;
  },
};

// Authentication API
export const authApi = {
  /**
   * Register a new user.
   * POST /auth/register
   * Returns 201 Created on success
   */
  register: async (data: UserCreate): Promise<User> => {
    const response = await api.post<User>('/auth/register', data);
    return response.data;
  },

  /**
   * Login and get access token.
   * POST /auth/login
   * Uses OAuth2PasswordRequestForm (form-urlencoded)
   */
  login: async (credentials: LoginCredentials): Promise<TokenResponse> => {
    const params = new URLSearchParams();
    params.append('username', credentials.username);
    params.append('password', credentials.password);
    
    const response = await api.post<TokenResponse>('/auth/login', params, {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
    });
    return response.data;
  },

  /**
   * Get current authenticated user information.
   * GET /auth/me
   * Requires authentication token
   */
  getCurrentUser: async (): Promise<User> => {
    const response = await api.get<User>('/auth/me');
    return response.data;
  },
};

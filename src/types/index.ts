export interface School {
  id: number;
  name: string;
  address?: string;
  phone?: string;
  email?: string;
  created_at: string;
  updated_at?: string;
}

export interface SchoolCreate {
  name: string;
  address?: string;
  phone?: string;
  email?: string;
}

export interface SchoolUpdate {
  name?: string;
  address?: string;
  phone?: string;
  email?: string;
}

export interface Student {
  id: number;
  first_name: string;
  last_name: string;
  email?: string;
  phone?: string;
  school_id: number;
  created_at: string;
  updated_at?: string;
  school?: School;
}

export interface StudentCreate {
  first_name: string;
  last_name: string;
  email?: string;
  phone?: string;
  school_id: number;
}

export interface StudentUpdate {
  first_name?: string;
  last_name?: string;
  email?: string;
  phone?: string;
  school_id?: number;
}

export enum InvoiceStatus {
  PENDING = "pending",
  PAID = "paid",
  OVERDUE = "overdue",
  CANCELLED = "cancelled"
}

export interface Invoice {
  id: number;
  invoice_number: string;
  student_id: number;
  amount: string;
  due_date: string;
  description?: string;
  status: InvoiceStatus;
  created_at: string;
  updated_at?: string;
  student?: Student;
}

export interface InvoiceCreate {
  invoice_number: string;
  student_id: number;
  amount: string;
  due_date: string;
  description?: string;
  status?: InvoiceStatus;
}

export interface InvoiceUpdate {
  invoice_number?: string;
  student_id?: number;
  amount?: string;
  due_date?: string;
  description?: string;
  status?: InvoiceStatus;
}

export interface InvoiceSummary {
  invoice_id: number;
  invoice_number: string;
  amount: string;
  paid_amount: string;
  pending_amount: string;
  status: InvoiceStatus;
  due_date: string;
}

export interface AccountStatus {
  total_invoiced: string;
  total_paid: string;
  total_pending: string;
  invoices: InvoiceSummary[];
}

// Authentication Types
export interface User {
  id: number;
  username: string;
  email: string;
  is_active: string;
  created_at: string;
  updated_at?: string;
}

export interface UserCreate {
  username: string;
  email: string;
  password: string;
}

export interface LoginCredentials {
  username: string;
  password: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
}

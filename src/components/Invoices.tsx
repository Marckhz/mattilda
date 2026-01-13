import { useState, useEffect } from 'react';
import { invoicesApi, studentsApi, schoolsApi } from '../services/api';
import type { Invoice, InvoiceCreate, InvoiceUpdate, Student, School, InvoiceStatus } from '../types';

export default function Invoices() {
  const [invoices, setInvoices] = useState<Invoice[]>([]);
  const [students, setStudents] = useState<Student[]>([]);
  const [schools, setSchools] = useState<School[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [showModal, setShowModal] = useState(false);
  const [editingInvoice, setEditingInvoice] = useState<Invoice | null>(null);
  const [filterStudentId, setFilterStudentId] = useState<number | undefined>(undefined);
  const [filterSchoolId, setFilterSchoolId] = useState<number | undefined>(undefined);
  const [formData, setFormData] = useState<InvoiceCreate>({
    invoice_number: '',
    student_id: 0,
    amount: '',
    due_date: '',
    description: '',
    status: 'pending' as InvoiceStatus,
  });

  useEffect(() => {
    loadSchools();
    loadStudents();
    loadInvoices();
  }, [filterStudentId, filterSchoolId]);

  const loadSchools = async () => {
    try {
      const data = await schoolsApi.getAll();
      setSchools(data);
    } catch (err) {
      console.error('Error loading schools:', err);
    }
  };

  const loadStudents = async () => {
    try {
      const data = await studentsApi.getAll(0, 1000);
      setStudents(data);
      if (data.length > 0 && !formData.student_id) {
        setFormData((prev) => ({ ...prev, student_id: data[0].id }));
      }
    } catch (err) {
      console.error('Error loading students:', err);
    }
  };

  const loadInvoices = async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await invoicesApi.getAll(0, 100, filterStudentId, filterSchoolId);
      setInvoices(data);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to load invoices');
      console.error('Error loading invoices:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!formData.student_id) {
      setError('Please select a student');
      return;
    }
    try {
      setError(null);
      if (editingInvoice) {
        await invoicesApi.update(editingInvoice.id, formData);
      } else {
        await invoicesApi.create(formData);
      }
      setShowModal(false);
      setEditingInvoice(null);
      setFormData({
        invoice_number: '',
        student_id: students[0]?.id || 0,
        amount: '',
        due_date: '',
        description: '',
        status: 'pending' as InvoiceStatus,
      });
      loadInvoices();
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to save invoice');
      console.error('Error saving invoice:', err);
    }
  };

  const handleEdit = (invoice: Invoice) => {
    setEditingInvoice(invoice);
    setFormData({
      invoice_number: invoice.invoice_number,
      student_id: invoice.student_id,
      amount: invoice.amount,
      due_date: invoice.due_date.split('T')[0],
      description: invoice.description || '',
      status: invoice.status,
    });
    setShowModal(true);
  };

  const handleDelete = async (id: number) => {
    if (!confirm('Are you sure you want to delete this invoice?')) return;
    try {
      setError(null);
      await invoicesApi.delete(id);
      loadInvoices();
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to delete invoice');
      console.error('Error deleting invoice:', err);
    }
  };

  const handleCloseModal = () => {
    setShowModal(false);
    setEditingInvoice(null);
    setFormData({
      invoice_number: '',
      student_id: students[0]?.id || 0,
      amount: '',
      due_date: '',
      description: '',
      status: 'pending' as InvoiceStatus,
    });
  };

  const getStatusColor = (status: InvoiceStatus) => {
    switch (status) {
      case 'paid':
        return 'bg-green-100 text-green-800';
      case 'overdue':
        return 'bg-red-100 text-red-800';
      case 'cancelled':
        return 'bg-gray-100 text-gray-800';
      default:
        return 'bg-yellow-100 text-yellow-800';
    }
  };

  if (loading && invoices.length === 0) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="text-gray-600">Loading invoices...</div>
      </div>
    );
  }

  return (
    <div className="px-4 py-6">
      <div className="flex justify-between items-center mb-6">
        <div>
          <h2 className="text-3xl font-bold text-gray-900">Invoices</h2>
          <p className="text-sm text-gray-600 mt-1">Manage billing and payments</p>
        </div>
        <button
          onClick={() => setShowModal(true)}
          className="btn-primary flex items-center space-x-2"
        >
          <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
          </svg>
          <span>Add Invoice</span>
        </button>
      </div>

      <div className="mb-4 grid grid-cols-1 md:grid-cols-2 gap-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Filter by School
          </label>
          <select
            value={filterSchoolId || ''}
            onChange={(e) => setFilterSchoolId(e.target.value ? Number(e.target.value) : undefined)}
            className="block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500"
          >
            <option value="">All Schools</option>
            {schools.map((school) => (
              <option key={school.id} value={school.id}>
                {school.name}
              </option>
            ))}
          </select>
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Filter by Student
          </label>
          <select
            value={filterStudentId || ''}
            onChange={(e) => setFilterStudentId(e.target.value ? Number(e.target.value) : undefined)}
            className="block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500"
          >
            <option value="">All Students</option>
            {students.map((student) => (
              <option key={student.id} value={student.id}>
                {student.first_name} {student.last_name}
              </option>
            ))}
          </select>
        </div>
      </div>

      {error && (
        <div className="mb-4 bg-red-50 border-l-4 border-red-400 text-red-700 px-4 py-3 rounded-lg">
          <p className="font-medium">{error}</p>
        </div>
      )}

      <div className="card overflow-hidden">
        <ul className="divide-y divide-gray-200">
          {invoices.length === 0 ? (
            <li className="px-6 py-4 text-center text-gray-500">
              No invoices found. Create your first invoice!
            </li>
          ) : (
            invoices.map((invoice) => (
              <li key={invoice.id} className="px-6 py-4">
                <div className="flex items-center justify-between">
                  <div className="flex-1">
                    <div className="flex items-center space-x-3">
                      <h3 className="text-lg font-medium text-gray-900">
                        {invoice.invoice_number}
                      </h3>
                      <span className={`px-2 py-1 rounded-full text-xs font-medium ${getStatusColor(invoice.status)}`}>
                        {invoice.status}
                      </span>
                    </div>
                    <div className="mt-2 text-sm text-gray-500">
                      <p>
                        Student: {invoice.student?.first_name} {invoice.student?.last_name} 
                        {invoice.student?.school && ` (${invoice.student.school.name})`}
                      </p>
                      <p>Amount: ${invoice.amount}</p>
                      <p>Due Date: {new Date(invoice.due_date).toLocaleDateString()}</p>
                      {invoice.description && <p>Description: {invoice.description}</p>}
                    </div>
                  </div>
                  <div className="flex space-x-2">
                    <button
                      onClick={() => handleEdit(invoice)}
                      className="px-3 py-1.5 text-sm font-medium text-primary-600 hover:text-primary-700 hover:bg-primary-50 rounded-lg transition-colors"
                    >
                      Edit
                    </button>
                    <button
                      onClick={() => handleDelete(invoice.id)}
                      className="text-red-600 hover:text-red-800"
                    >
                      Delete
                    </button>
                  </div>
                </div>
              </li>
            ))
          )}
        </ul>
      </div>

      {showModal && (
        <div className="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full z-50">
          <div className="relative top-20 mx-auto p-5 border w-96 shadow-lg rounded-md bg-white">
            <div className="mt-3">
              <h3 className="text-lg font-medium text-gray-900 mb-4">
                {editingInvoice ? 'Edit Invoice' : 'Add Invoice'}
              </h3>
              <form onSubmit={handleSubmit} className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700">Invoice Number *</label>
                  <input
                    type="text"
                    required
                    value={formData.invoice_number}
                    onChange={(e) => setFormData({ ...formData, invoice_number: e.target.value })}
                    className="input-field"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700">Student *</label>
                  <select
                    required
                    value={formData.student_id}
                    onChange={(e) => setFormData({ ...formData, student_id: Number(e.target.value) })}
                    className="input-field"
                  >
                    <option value={0}>Select a student</option>
                    {students.map((student) => (
                      <option key={student.id} value={student.id}>
                        {student.first_name} {student.last_name} - {student.school?.name}
                      </option>
                    ))}
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700">Amount *</label>
                  <input
                    type="number"
                    step="0.01"
                    min="0.01"
                    required
                    value={formData.amount}
                    onChange={(e) => setFormData({ ...formData, amount: e.target.value })}
                    className="input-field"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700">Due Date *</label>
                  <input
                    type="date"
                    required
                    value={formData.due_date}
                    onChange={(e) => setFormData({ ...formData, due_date: e.target.value })}
                    className="input-field"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700">Status</label>
                  <select
                    value={formData.status}
                    onChange={(e) => setFormData({ ...formData, status: e.target.value as InvoiceStatus })}
                    className="input-field"
                  >
                    <option value="pending">Pending</option>
                    <option value="paid">Paid</option>
                    <option value="overdue">Overdue</option>
                    <option value="cancelled">Cancelled</option>
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700">Description</label>
                  <textarea
                    value={formData.description}
                    onChange={(e) => setFormData({ ...formData, description: e.target.value })}
                    rows={3}
                    className="input-field"
                  />
                </div>
                <div className="flex justify-end space-x-3 pt-4">
                  <button
                    type="button"
                    onClick={handleCloseModal}
                    className="px-4 py-2 bg-gray-300 text-gray-700 rounded-md hover:bg-gray-400"
                  >
                    Cancel
                  </button>
                  <button
                    type="submit"
                    className="btn-primary"
                  >
                    {editingInvoice ? 'Update' : 'Create'}
                  </button>
                </div>
              </form>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

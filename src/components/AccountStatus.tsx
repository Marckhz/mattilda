import { useState, useEffect } from 'react';
import { accountStatusApi, schoolsApi, studentsApi } from '../services/api';
import type { AccountStatus, School, Student } from '../types';

type ViewType = 'school' | 'student';

export default function AccountStatusComponent() {
  const [viewType, setViewType] = useState<ViewType>('school');
  const [schools, setSchools] = useState<School[]>([]);
  const [students, setStudents] = useState<Student[]>([]);
  const [selectedSchoolId, setSelectedSchoolId] = useState<number | null>(null);
  const [selectedStudentId, setSelectedStudentId] = useState<number | null>(null);
  const [accountStatus, setAccountStatus] = useState<AccountStatus | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadSchools();
    loadStudents();
  }, []);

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
    } catch (err) {
      console.error('Error loading students:', err);
    }
  };

  const handleLoadStatus = async () => {
    if (viewType === 'school' && !selectedSchoolId) {
      setError('Please select a school');
      return;
    }
    if (viewType === 'student' && !selectedStudentId) {
      setError('Please select a student');
      return;
    }

    try {
      setLoading(true);
      setError(null);
      let status: AccountStatus;
      if (viewType === 'school' && selectedSchoolId) {
        status = await accountStatusApi.getSchoolStatus(selectedSchoolId);
      } else if (viewType === 'student' && selectedStudentId) {
        status = await accountStatusApi.getStudentStatus(selectedStudentId);
      } else {
        return;
      }
      setAccountStatus(status);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to load account status');
      console.error('Error loading account status:', err);
      setAccountStatus(null);
    } finally {
      setLoading(false);
    }
  };

  const formatCurrency = (amount: string) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
    }).format(parseFloat(amount));
  };

  return (
    <div className="px-4 py-6">
      <div className="mb-6">
        <h2 className="text-3xl font-bold text-gray-900">Account Status</h2>
        <p className="text-sm text-gray-600 mt-1">View financial summaries and payment details</p>
      </div>

      <div className="card mb-6">
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            View Account Status For
          </label>
          <div className="flex space-x-4">
            <label className="flex items-center">
              <input
                type="radio"
                value="school"
                checked={viewType === 'school'}
                onChange={(e) => {
                  setViewType(e.target.value as ViewType);
                  setAccountStatus(null);
                  setSelectedStudentId(null);
                }}
                className="mr-2"
              />
              School
            </label>
            <label className="flex items-center">
              <input
                type="radio"
                value="student"
                checked={viewType === 'student'}
                onChange={(e) => {
                  setViewType(e.target.value as ViewType);
                  setAccountStatus(null);
                  setSelectedSchoolId(null);
                }}
                className="mr-2"
              />
              Student
            </label>
          </div>
        </div>

        <div className="mb-4">
          {viewType === 'school' ? (
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Select School
              </label>
              <select
                value={selectedSchoolId || ''}
                onChange={(e) => setSelectedSchoolId(e.target.value ? Number(e.target.value) : null)}
                className="input-field"
              >
                <option value="">Select a school</option>
                {schools.map((school) => (
                  <option key={school.id} value={school.id}>
                    {school.name}
                  </option>
                ))}
              </select>
            </div>
          ) : (
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Select Student
              </label>
              <select
                value={selectedStudentId || ''}
                onChange={(e) => setSelectedStudentId(e.target.value ? Number(e.target.value) : null)}
                className="input-field"
              >
                <option value="">Select a student</option>
                {students.map((student) => (
                  <option key={student.id} value={student.id}>
                    {student.first_name} {student.last_name} - {student.school?.name}
                  </option>
                ))}
              </select>
            </div>
          )}
        </div>

        <button
          onClick={handleLoadStatus}
          disabled={loading || (viewType === 'school' && !selectedSchoolId) || (viewType === 'student' && !selectedStudentId)}
          className="btn-primary disabled:bg-gray-400 disabled:cursor-not-allowed"
        >
          {loading ? 'Loading...' : 'Load Account Status'}
        </button>
      </div>

      {error && (
        <div className="mb-4 bg-red-50 border-l-4 border-red-400 text-red-700 px-4 py-3 rounded-lg">
          <p className="font-medium">{error}</p>
        </div>
      )}

      {accountStatus && (
        <div className="card">
          <h3 className="text-xl font-semibold text-gray-900 mb-4">Account Summary</h3>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
            <div className="bg-gradient-to-br from-primary-50 to-primary-100 p-6 rounded-xl border border-primary-200">
              <p className="text-sm font-medium text-primary-700 mb-2">Total Invoiced</p>
              <p className="text-3xl font-bold text-primary-900">
                {formatCurrency(accountStatus.total_invoiced)}
              </p>
            </div>
            <div className="bg-gradient-to-br from-accent-50 to-accent-100 p-6 rounded-xl border border-accent-200">
              <p className="text-sm font-medium text-accent-700 mb-2">Total Paid</p>
              <p className="text-3xl font-bold text-accent-900">
                {formatCurrency(accountStatus.total_paid)}
              </p>
            </div>
            <div className="bg-gradient-to-br from-yellow-50 to-yellow-100 p-6 rounded-xl border border-yellow-200">
              <p className="text-sm font-medium text-yellow-700 mb-2">Total Pending</p>
              <p className="text-3xl font-bold text-yellow-900">
                {formatCurrency(accountStatus.total_pending)}
              </p>
            </div>
          </div>

          <div>
            <h4 className="text-lg font-semibold text-gray-900 mb-3">Invoices</h4>
            {accountStatus.invoices.length === 0 ? (
              <p className="text-gray-500">No invoices found.</p>
            ) : (
              <div className="overflow-x-auto">
                <table className="min-w-full divide-y divide-gray-200">
                  <thead className="bg-gray-50">
                    <tr>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                        Invoice Number
                      </th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                        Amount
                      </th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                        Paid
                      </th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                        Pending
                      </th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                        Status
                      </th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                        Due Date
                      </th>
                    </tr>
                  </thead>
                  <tbody className="bg-white divide-y divide-gray-200">
                    {accountStatus.invoices.map((invoice) => (
                      <tr key={invoice.invoice_id}>
                        <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                          {invoice.invoice_number}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                          {formatCurrency(invoice.amount)}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-green-600">
                          {formatCurrency(invoice.paid_amount)}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-yellow-600">
                          {formatCurrency(invoice.pending_amount)}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap">
                          <span
                            className={`px-2 py-1 rounded-full text-xs font-medium ${
                              invoice.status === 'paid'
                                ? 'bg-green-100 text-green-800'
                                : invoice.status === 'overdue'
                                ? 'bg-red-100 text-red-800'
                                : invoice.status === 'cancelled'
                                ? 'bg-gray-100 text-gray-800'
                                : 'bg-yellow-100 text-yellow-800'
                            }`}
                          >
                            {invoice.status}
                          </span>
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                          {new Date(invoice.due_date).toLocaleDateString()}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}

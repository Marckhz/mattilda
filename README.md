# Mattilda Frontend

A modern, beautiful React frontend for the [Mattilda](https://mattilda.io/) School Management System. This application provides a comprehensive interface for managing schools, students, invoices, and account status with a focus on financial operations for educational institutions.

![Mattilda](https://mattilda.io/)

## ✨ Features

### 🔐 Authentication
- **User Registration**: Create new accounts with username, email, and password validation
- **Secure Login**: JWT token-based authentication with OAuth2PasswordRequestForm
- **Protected Routes**: All main features require authentication
- **Session Management**: Automatic token validation and refresh
- **Persistent Sessions**: Token stored in localStorage for seamless user experience

### 🏫 Schools Management
- **CRUD Operations**: Full create, read, update, and delete functionality
- **School Listing**: Paginated list of all schools
- **School Details**: View and edit school information (name, address, phone, email)
- **Modern UI**: Beautiful card-based interface with smooth animations

### 👥 Students Management
- **Student CRUD**: Complete student management system
- **School Association**: Link students to their respective schools
- **Filtering**: Filter students by school
- **Student Profiles**: Manage student contact information

### 💰 Invoices Management
- **Invoice CRUD**: Create, view, edit, and delete invoices
- **Status Tracking**: Monitor invoice status (pending, paid, overdue, cancelled)
- **Advanced Filtering**: Filter by school or student
- **Color-Coded Status**: Visual status indicators for quick recognition

### 📊 Account Status
- **Financial Overview**: View account status for schools or students
- **Summary Cards**: Total invoiced, paid, and pending amounts
- **Detailed Breakdown**: Comprehensive invoice list with payment details
- **Visual Analytics**: Gradient cards for financial metrics

## 🛠️ Tech Stack

- **React 18** - Modern React with hooks
- **TypeScript** - Type-safe development
- **Vite** - Lightning-fast build tool and dev server
- **React Router v6** - Client-side routing
- **Axios** - HTTP client for API requests
- **Tailwind CSS** - Utility-first CSS framework
- **Inter Font** - Modern, professional typography

## 🎨 Design System

### Brand Colors
The application uses Mattilda's brand color palette:

- **Primary Blue**: `#0ea5e9` - Main brand color for buttons, links, and accents
- **Accent Green**: `#22c55e` - Success states and positive actions
- **Extended Palette**: Full 50-900 shade range for each color

### UI Components
- **Modern Cards**: Soft shadows with hover effects
- **Gradient Backgrounds**: Subtle gradients throughout the app
- **Smooth Transitions**: 200ms transitions for all interactive elements
- **Responsive Design**: Mobile-first approach with breakpoints

## 🚀 Getting Started

### Prerequisites

- **Node.js** 18.0 or higher
- **npm**, **yarn**, or **pnpm** package manager
- **Backend API** running (see [Backend Setup](#backend-setup))

### Installation

1. **Clone the repository** (if applicable) or navigate to the project directory:
```bash
cd matilda_fe
```

2. **Install dependencies**:
```bash
npm install
# or
yarn install
# or
pnpm install
```

3. **Configure environment variables** (optional):
Create a `.env` file in the root directory:
```env
VITE_API_BASE_URL=http://localhost:8000
```

If not set, the app defaults to `http://localhost:8000`.

### Development

Start the development server:
```bash
npm run dev
```

The application will be available at `http://localhost:3000`.

The dev server includes:
- Hot Module Replacement (HMR)
- Fast refresh for React components
- TypeScript type checking
- ESLint integration

### Building for Production

Build the application for production:
```bash
npm run build
```

The optimized production build will be in the `dist` directory, ready for deployment.

### Preview Production Build

Preview the production build locally:
```bash
npm run preview
```

### Linting

Run ESLint to check code quality:
```bash
npm run lint
```

## 📁 Project Structure

```
matilda_fe/
├── public/                 # Static assets
├── src/
│   ├── components/         # React components
│   │   ├── Schools.tsx     # Schools management page
│   │   ├── Students.tsx    # Students management page
│   │   ├── Invoices.tsx    # Invoices management page
│   │   ├── AccountStatus.tsx # Account status viewer
│   │   ├── Login.tsx       # Login page
│   │   ├── Register.tsx    # Registration page
│   │   └── ProtectedRoute.tsx # Route protection wrapper
│   ├── contexts/           # React contexts
│   │   └── AuthContext.tsx # Authentication state management
│   ├── services/           # API service layer
│   │   └── api.ts         # API client with interceptors
│   ├── types/              # TypeScript type definitions
│   │   └── index.ts       # Shared interfaces and types
│   ├── App.tsx             # Main app component with routing
│   ├── main.tsx            # Application entry point
│   └── index.css           # Global styles and Tailwind directives
├── index.html              # HTML template
├── package.json            # Dependencies and scripts
├── tsconfig.json           # TypeScript configuration
├── tailwind.config.js      # Tailwind CSS configuration
├── vite.config.ts          # Vite configuration
└── README.md               # This file
```

## 🔌 API Integration

### Backend Setup

Ensure the [Mattilda Backend API](https://github.com/your-org/matilda) is running:

1. The backend should be accessible at `http://localhost:8000` (or your configured URL)
2. CORS is configured to allow requests from the frontend
3. All endpoints are documented in `API_ENDPOINTS.md`

### API Endpoints

The frontend consumes the following API endpoints:

#### Authentication
- `POST /auth/register` - User registration
- `POST /auth/login` - User login
- `GET /auth/me` - Get current user

#### Schools
- `GET /schools` - List schools
- `GET /schools/{id}` - Get school by ID
- `POST /schools` - Create school
- `PUT /schools/{id}` - Update school
- `DELETE /schools/{id}` - Delete school

#### Students
- `GET /students` - List students (with optional school filter)
- `GET /students/{id}` - Get student by ID
- `POST /students` - Create student
- `PUT /students/{id}` - Update student
- `DELETE /students/{id}` - Delete student

#### Invoices
- `GET /invoices` - List invoices (with optional filters)
- `GET /invoices/{id}` - Get invoice by ID
- `POST /invoices` - Create invoice
- `PUT /invoices/{id}` - Update invoice
- `DELETE /invoices/{id}` - Delete invoice

#### Account Status
- `GET /account-status/schools/{id}` - Get school account status
- `GET /account-status/students/{id}` - Get student account status

See `API_ENDPOINTS.md` for detailed endpoint documentation.

### Authentication Flow

1. User registers or logs in
2. Backend returns JWT token
3. Token is stored in localStorage
4. Token is automatically added to all API requests via axios interceptor
5. On 401 errors, user is automatically redirected to login
6. Token is validated on app load

## 🎯 Usage Guide

### First Time Setup

1. Start the backend API server
2. Start the frontend dev server: `npm run dev`
3. Navigate to `http://localhost:3000`
4. Register a new account or login
5. Start managing schools, students, and invoices!

### Managing Schools

1. Click "Schools" in the navigation
2. Click "Add School" to create a new school
3. Fill in school details (name, address, phone, email)
4. Use "Edit" to modify existing schools
5. Use "Delete" to remove schools (with confirmation)

### Managing Students

1. Click "Students" in the navigation
2. Optionally filter by school using the dropdown
3. Click "Add Student" to create a new student
4. Associate students with schools
5. Manage student contact information

### Managing Invoices

1. Click "Invoices" in the navigation
2. Filter by school or student as needed
3. Click "Add Invoice" to create a new invoice
4. Set invoice amount, due date, and status
5. Track payment status with color-coded badges

### Viewing Account Status

1. Click "Account Status" in the navigation
2. Choose to view by "School" or "Student"
3. Select the school or student from the dropdown
4. Click "Load Account Status"
5. View financial summary and detailed invoice breakdown

## 🎨 Customization

### Brand Colors

Edit `tailwind.config.js` to customize colors:

```javascript
colors: {
  primary: {
    500: '#0ea5e9', // Your primary color
    // ... other shades
  }
}
```

### Component Styles

Custom component classes are defined in `src/index.css`:
- `.btn-primary` - Primary action buttons
- `.btn-secondary` - Secondary buttons
- `.card` - Card containers
- `.input-field` - Form input fields

### Typography

The app uses Inter font family. To change, update:
1. `index.html` - Font import
2. `tailwind.config.js` - Font family configuration

## 🐛 Troubleshooting

### Common Issues

**API Connection Errors**
- Ensure the backend is running on the configured port
- Check `VITE_API_BASE_URL` in `.env` file
- Verify CORS settings on the backend

**Authentication Issues**
- Clear localStorage if tokens are corrupted
- Check browser console for error messages
- Verify backend authentication endpoints are working

**Build Errors**
- Delete `node_modules` and reinstall: `rm -rf node_modules && npm install`
- Clear Vite cache: `rm -rf node_modules/.vite`
- Check TypeScript errors: `npm run build`

**Styling Issues**
- Ensure Tailwind is processing correctly
- Check `tailwind.config.js` for correct content paths
- Restart dev server after config changes

## 📝 Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint

## 🔒 Security

- JWT tokens stored in localStorage
- Automatic token validation on app load
- Protected routes require authentication
- API requests include Authorization headers
- 401 errors trigger automatic logout

## 🤝 Contributing

1. Create a feature branch
2. Make your changes
3. Ensure code passes linting: `npm run lint`
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is part of the Mattilda School Management System.

## 🔗 Links

- [Mattilda Website](https://mattilda.io/)
- [API Documentation](./API_ENDPOINTS.md)
- [Backend Repository](../matilda) (if applicable)

## 📞 Support

For issues, questions, or contributions, please contact the development team or open an issue in the repository.

---

Built with ❤️ for educational institutions

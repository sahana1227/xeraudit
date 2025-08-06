# XERAUDITRON Form Validation System

A comprehensive website form validation and analytics detection tool with real-time activity logging.

## 🚀 Features

### ✅ **Form Validation**
- **Multi-page crawling**: Automatically crawls websites to find all forms
- **Smart form detection**: Identifies forms with 2+ input fields
- **Form classification**: Categorizes forms (Login, Registration, Contact, etc.)
- **Accessibility scoring**: Evaluates form accessibility compliance
- **Input analysis**: Detailed analysis of form inputs and validation rules

### ✅ **Analytics Detection**
- **10+ Analytics Tools**: Detects Google Analytics, Facebook Pixel, Hotjar, Mixpanel, etc.
- **Confidence scoring**: Provides confidence levels for each detection
- **Tool categorization**: Groups tools by type (Analytics, Social Media, Heatmaps, A/B Testing)

### ✅ **Activity Log**
- **Real-time tracking**: Shows form start, process, and submit activities
- **Analytics events**: Displays analytics tool detection events
- **Progress monitoring**: Real-time progress updates during analysis
- **Timeline view**: Chronological display of all activities

### ✅ **Modern UI**
- **Beautiful design**: Clean, modern interface with green theme
- **Responsive layout**: Works on all screen sizes
- **Smooth animations**: Engaging user experience with animations
- **Professional feedback**: Clear status indicators and progress bars

## 🛠️ Installation

### Prerequisites
- Python 3.8+
- Node.js 16+ (for frontend)
- pip (Python package manager)

### Backend Setup

1. **Install Python dependencies**:
   ```bash
   pip install -r requirements_backend.txt
   ```

2. **Start the backend server**:
   ```bash
   python start_backend.py
   ```

   The backend will be available at `http://localhost:5000`

### Frontend Setup

1. **Install Node.js dependencies**:
   ```bash
   npm install
   # or
   pnpm install
   ```

2. **Start the development server**:
   ```bash
   npm run dev
   # or
   pnpm dev
   ```

   The frontend will be available at `http://localhost:3000`

## 📡 API Endpoints

### Form Validation
```http
POST /api/form-validation
Content-Type: application/json

{
  "url": "https://example.com"
}
```

**Response**:
```json
{
  "url": "https://example.com",
  "timestamp": "2024-01-15T10:30:00Z",
  "status": "success",
  "total_pages_crawled": 5,
  "forms_found": 8,
  "forms_with_multiple_inputs": 6,
  "detailed_forms": [...],
  "form_types_breakdown": {
    "Contact Form": 2,
    "Login Form": 1,
    "Registration Form": 1
  },
  "analytics_tools": {
    "detected_tools": {
      "Google Analytics": {
        "detected": true,
        "confidence": 95,
        "category": "Analytics"
      }
    },
    "total_detected": 1
  },
  "activity_log": [...]
}
```

### Other Endpoints
- `POST /api/analyze` - Main analysis
- `POST /api/quick-links` - Quick links extraction
- `POST /api/analyze-all-links` - Deep analysis
- `POST /api/export/<format>` - Export results (CSV/JSON)
- `GET /api/health` - Health check

## 🎯 Usage

### 1. **Form Validation Button**
- Click the **"Form Validation"** button (4th button in the grid)
- Enter a website URL (e.g., `example.com` or `https://example.com`)
- The system will automatically:
  - Crawl the website for forms
  - Detect analytics tools
  - Generate activity logs
  - Display comprehensive results

### 2. **Activity Log**
The Activity Log shows real-time tracking of:
- **Form crawling start/completion**
- **Form analysis events** (start, process, submit)
- **Analytics tool detection**
- **Progress updates**
- **Error handling**

### 3. **Results Display**
Results include:
- **Form summary**: Total forms found, forms with multiple inputs
- **Form types breakdown**: Categorization of forms
- **Detailed form analysis**: Input counts, accessibility scores, validation rules
- **Analytics detection**: Tools found with confidence levels
- **Activity timeline**: Complete log of all activities

## 🔧 Configuration

### Backend Configuration
Edit `modules/form_validator_backend.py` to customize:
- **User agents**: Add more browser user agents
- **Analytics patterns**: Add new analytics tool detection patterns
- **Crawling limits**: Adjust max pages and rate limiting
- **Form classification**: Modify form type detection rules

### Frontend Configuration
Edit `app/page.tsx` to customize:
- **UI theme**: Modify colors and styling
- **Animation settings**: Adjust animation durations
- **Progress indicators**: Customize progress display

## 📊 Analytics Tools Detected

The system detects the following analytics tools:

| Tool | Category | Detection Patterns |
|------|----------|-------------------|
| Google Analytics | Analytics | gtag, ga(), GTM-, UA-, G- |
| Facebook Pixel | Social Media | fbevents, fbq(), FB_PIXEL_ID |
| Hotjar | Heatmaps | hotjar, hjsv, _hjSettings |
| Mixpanel | Analytics | mixpanel, mixpanel.track |
| Segment | Analytics | analytics.track, segment, ajs_ |
| Amplitude | Analytics | amplitude, amplitude.getInstance |
| Piwik/Matomo | Analytics | piwik, matomo, _paq |
| Crazy Egg | Heatmaps | crazyegg, CE2 |
| Optimizely | A/B Testing | optimizely, optimizelyData |
| VWO | A/B Testing | VWO, vwo_ |

## 🎨 Form Classification

Forms are automatically classified into these types:
- **Login Form**: Password + email/text inputs
- **Registration Form**: Password + multiple inputs
- **Contact Form**: Email + textarea
- **Newsletter Form**: Email + minimal inputs
- **Search Form**: Search input type
- **Payment Form**: Payment-related keywords
- **Booking Form**: Date inputs or booking keywords
- **Quote Form**: Quote/estimate keywords
- **General Form**: Default classification

## 🔍 Accessibility Scoring

Forms are scored based on:
- **Labels**: Presence of form labels (+20 points)
- **Required indicators**: Required field markers (+15 points)
- **Fieldsets**: Proper form grouping (+10 points)
- **ARIA attributes**: Accessibility attributes (+15 points)
- **Input types**: Proper HTML5 input types (+10 points)

## 🚨 Error Handling

The system includes comprehensive error handling:
- **Network failures**: Automatic retry with different strategies
- **Rate limiting**: Intelligent delays between requests
- **Blocked access**: Fallback to pattern-based analysis
- **Invalid URLs**: Proper validation and error messages
- **Timeout handling**: Configurable timeouts for all requests

## 📈 Performance

### Optimization Features
- **Rate limiting**: Prevents overwhelming target servers
- **Caching**: Reduces redundant requests
- **Parallel processing**: Efficient multi-page analysis
- **Memory management**: Optimized for large websites
- **Timeout handling**: Prevents hanging requests

### Performance Metrics
- **Typical analysis time**: 1-2 minutes for most websites
- **Max pages crawled**: Configurable (default: 20)
- **Concurrent requests**: Limited to prevent server overload
- **Memory usage**: Optimized for efficiency

## 🔧 Development

### Project Structure
```
xerauditron-till_form_validation/
├── app/                          # Next.js frontend
│   ├── api/                      # API routes
│   │   └── form-validation/      # Form validation API
│   ├── page.tsx                  # Main page
│   └── globals.css               # Global styles
├── components/                   # React components
│   ├── activity-log.tsx          # Activity log component
│   └── ui/                       # UI components
├── modules/                      # Python backend modules
│   ├── form_validator_backend.py # Main form validator
│   └── form_validator.py         # Original form validator
├── app.py                        # Flask backend server
├── start_backend.py              # Backend startup script
└── requirements_backend.txt      # Python dependencies
```

### Adding New Features

1. **New Analytics Tool**:
   - Add patterns to `analytics_patterns` in `form_validator_backend.py`
   - Update detection logic in `_detect_analytics()`

2. **New Form Type**:
   - Add classification rules in `_classify_form()`
   - Update form type patterns

3. **New Activity Event**:
   - Add event type to `ActivityType` enum
   - Update activity generation logic

## 🐛 Troubleshooting

### Common Issues

1. **"Failed to fetch main page"**
   - Check internet connection
   - Verify URL is accessible
   - Try with different user agents

2. **"No forms found"**
   - Website may use JavaScript-rendered forms
   - Check if forms are dynamically loaded
   - Verify website structure

3. **"Analytics detection failed"**
   - Analytics tools may be blocked
   - Check website's privacy settings
   - Verify detection patterns

### Debug Mode
Enable debug logging by setting:
```python
logging.basicConfig(level=logging.DEBUG)
```

## 📝 License

This project is part of the XERAUDITRON website analysis platform.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📞 Support

For support and questions:
- Check the troubleshooting section
- Review the API documentation
- Examine the activity logs for errors
- Verify backend server is running

---

**XERAUDITRON Form Validation System** - Advanced website form analysis with real-time activity tracking and analytics detection. 
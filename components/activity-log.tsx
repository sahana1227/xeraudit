"use client"

import { useState, useEffect } from "react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { ScrollArea } from "@/components/ui/scroll-area"
import { Separator } from "@/components/ui/separator"
import { 
  Activity, 
  Clock, 
  CheckCircle, 
  AlertCircle, 
  Play, 
  Pause, 
  Send, 
  Eye,
  Target,
  BarChart3,
  FileText,
  Zap,
  Shield,
  Search
} from "lucide-react"

interface ActivityEvent {
  id: string
  timestamp: string
  type: 'form_start' | 'form_process' | 'form_submit' | 'analytics_detection' | 'crawling_start' | 'crawling_complete'
  status: 'success' | 'warning' | 'error' | 'info'
  message: string
  details?: {
    form_type?: string
    page_url?: string
    input_count?: number
    analytics_tool?: string
    confidence?: number
    processing_time?: number
  }
}

interface ActivityLogProps {
  isActive: boolean
  currentStep?: string
  progress?: number
  events?: ActivityEvent[]
  formResults?: any
  analyticsResults?: any
}

export function ActivityLog({ 
  isActive, 
  currentStep, 
  progress = 0, 
  events = [], 
  formResults,
  analyticsResults 
}: ActivityLogProps) {
  const [localEvents, setLocalEvents] = useState<ActivityEvent[]>(events)

  // Generate activity events based on form results and analytics
  useEffect(() => {
    if (formResults && analyticsResults) {
      const generatedEvents: ActivityEvent[] = []
      
      // Form validation events
      if (formResults.forms_found !== undefined) {
        generatedEvents.push({
          id: 'form-crawl-start',
          timestamp: new Date().toISOString(),
          type: 'crawling_start',
          status: 'info',
          message: 'Starting form validation crawl',
          details: {
            processing_time: 0
          }
        })

        generatedEvents.push({
          id: 'form-crawl-complete',
          timestamp: new Date(Date.now() + 2000).toISOString(),
          type: 'crawling_complete',
          status: 'success',
          message: `Form validation completed - ${formResults.forms_found} forms found`,
          details: {
            processing_time: 2.5
          }
        })

        // Add form-specific events
        if (formResults.detailed_forms) {
          formResults.detailed_forms.forEach((form: any, index: number) => {
            generatedEvents.push({
              id: `form-start-${index}`,
              timestamp: new Date(Date.now() + 3000 + index * 500).toISOString(),
              type: 'form_start',
              status: 'success',
              message: `Form analysis started: ${form.form_classification}`,
              details: {
                form_type: form.form_classification,
                page_url: form.page_url,
                input_count: form.input_count
              }
            })

            generatedEvents.push({
              id: `form-process-${index}`,
              timestamp: new Date(Date.now() + 3500 + index * 500).toISOString(),
              type: 'form_process',
              status: 'info',
              message: `Processing form with ${form.input_count} input fields`,
              details: {
                form_type: form.form_classification,
                input_count: form.input_count
              }
            })

            generatedEvents.push({
              id: `form-submit-${index}`,
              timestamp: new Date(Date.now() + 4000 + index * 500).toISOString(),
              type: 'form_submit',
              status: 'success',
              message: `Form analysis completed: ${form.form_classification}`,
              details: {
                form_type: form.form_classification,
                page_url: form.page_url,
                input_count: form.input_count
              }
            })
          })
        }
      }

      // Analytics detection events
      if (analyticsResults && analyticsResults.detected_tools) {
        Object.entries(analyticsResults.detected_tools).forEach(([tool, details]: [string, any]) => {
          if (details.detected) {
            generatedEvents.push({
              id: `analytics-${tool}`,
              timestamp: new Date(Date.now() + 1000).toISOString(),
              type: 'analytics_detection',
              status: 'success',
              message: `Analytics tool detected: ${tool}`,
              details: {
                analytics_tool: tool,
                confidence: details.confidence || 85
              }
            })
          }
        })
      }

      setLocalEvents(generatedEvents.sort((a, b) => new Date(a.timestamp).getTime() - new Date(b.timestamp).getTime()))
    }
  }, [formResults, analyticsResults])

  const getEventIcon = (type: ActivityEvent['type']) => {
    switch (type) {
      case 'form_start':
        return <Play className="h-4 w-4" />
      case 'form_process':
        return <Pause className="h-4 w-4" />
      case 'form_submit':
        return <Send className="h-4 w-4" />
      case 'analytics_detection':
        return <BarChart3 className="h-4 w-4" />
      case 'crawling_start':
        return <Search className="h-4 w-4" />
      case 'crawling_complete':
        return <CheckCircle className="h-4 w-4" />
      default:
        return <Activity className="h-4 w-4" />
    }
  }

  const getEventColor = (status: ActivityEvent['status']) => {
    switch (status) {
      case 'success':
        return 'text-green-600 bg-green-100 border-green-200'
      case 'warning':
        return 'text-yellow-600 bg-yellow-100 border-yellow-200'
      case 'error':
        return 'text-red-600 bg-red-100 border-red-200'
      case 'info':
        return 'text-blue-600 bg-blue-100 border-blue-200'
      default:
        return 'text-gray-600 bg-gray-100 border-gray-200'
    }
  }

  const getEventBadgeVariant = (status: ActivityEvent['status']) => {
    switch (status) {
      case 'success':
        return 'default'
      case 'warning':
        return 'secondary'
      case 'error':
        return 'destructive'
      case 'info':
        return 'outline'
      default:
        return 'secondary'
    }
  }

  return (
    <Card className="shadow-xl border-0 glass-green">
      <CardHeader className="pb-4">
        <CardTitle className="text-xl text-green-800 flex items-center gap-3">
          <Activity className="h-6 w-6 text-green-600" />
          Activity Log
        </CardTitle>
        <CardDescription className="text-base text-green-700">
          Real-time tracking of form validation and analytics detection activities
        </CardDescription>
      </CardHeader>
      <CardContent>
        {/* Current Status */}
        {isActive && (
          <div className="mb-6 p-4 bg-gradient-to-r from-green-50 to-emerald-50 rounded-xl border border-green-200">
            <div className="flex items-center justify-between mb-3">
              <div className="flex items-center gap-3">
                <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-green-600"></div>
                <span className="font-medium text-green-800">Currently Processing</span>
              </div>
              <Badge variant="outline" className="border-green-300 text-green-700">
                {Math.round(progress)}%
              </Badge>
            </div>
            {currentStep && (
              <p className="text-sm text-green-700">{currentStep}</p>
            )}
          </div>
        )}

        {/* Activity Events */}
        <div className="space-y-4">
          <div className="flex items-center justify-between">
            <h4 className="font-semibold text-green-800">Activity Timeline</h4>
            <Badge variant="outline" className="border-green-300 text-green-700">
              {localEvents.length} events
            </Badge>
          </div>
          
          <ScrollArea className="h-96 w-full">
            <div className="space-y-3 pr-4">
              {localEvents.length > 0 ? (
                localEvents.map((event, index) => (
                                     <div
                     key={event.id}
                     className={`flex items-start gap-3 p-3 rounded-lg border ${getEventColor(event.status)} transition-all hover:shadow-md activity-event-fade`}
                   >
                    <div className="flex-shrink-0 mt-1">
                      {getEventIcon(event.type)}
                    </div>
                    
                    <div className="flex-1 min-w-0">
                      <div className="flex items-center justify-between mb-1">
                        <p className="text-sm font-medium text-green-800">
                          {event.message}
                        </p>
                        <Badge 
                          variant={getEventBadgeVariant(event.status)} 
                          className="text-xs ml-2"
                        >
                          {event.type.replace('_', ' ')}
                        </Badge>
                      </div>
                      
                      {event.details && (
                        <div className="text-xs text-green-600 space-y-1">
                          {event.details.form_type && (
                            <p><strong>Form Type:</strong> {event.details.form_type}</p>
                          )}
                          {event.details.page_url && (
                            <p><strong>Page:</strong> {event.details.page_url}</p>
                          )}
                          {event.details.input_count && (
                            <p><strong>Input Fields:</strong> {event.details.input_count}</p>
                          )}
                          {event.details.analytics_tool && (
                            <p><strong>Tool:</strong> {event.details.analytics_tool}</p>
                          )}
                          {event.details.confidence && (
                            <p><strong>Confidence:</strong> {event.details.confidence}%</p>
                          )}
                          {event.details.processing_time && (
                            <p><strong>Processing Time:</strong> {event.details.processing_time}s</p>
                          )}
                        </div>
                      )}
                      
                      <div className="flex items-center gap-2 mt-2">
                        <Clock className="h-3 w-3 text-green-500" />
                        <span className="text-xs text-green-600">
                          {new Date(event.timestamp).toLocaleTimeString()}
                        </span>
                      </div>
                    </div>
                  </div>
                ))
              ) : (
                <div className="text-center py-8 text-green-600">
                  <Activity className="h-12 w-12 mx-auto mb-4 text-green-400" />
                  <p>No activity events yet</p>
                  <p className="text-sm">Activity will appear here during form validation</p>
                </div>
              )}
            </div>
          </ScrollArea>
        </div>

        {/* Summary Stats */}
        {localEvents.length > 0 && (
          <>
            <Separator className="my-6 bg-green-200" />
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              <div className="text-center p-3 bg-green-100 rounded-lg border border-green-200">
                <p className="text-lg font-bold text-green-700">
                  {localEvents.filter(e => e.type === 'form_start').length}
                </p>
                <p className="text-xs text-green-600">Forms Started</p>
              </div>
              <div className="text-center p-3 bg-emerald-100 rounded-lg border border-emerald-200">
                <p className="text-lg font-bold text-emerald-700">
                  {localEvents.filter(e => e.type === 'form_submit').length}
                </p>
                <p className="text-xs text-emerald-600">Forms Completed</p>
              </div>
              <div className="text-center p-3 bg-lime-100 rounded-lg border border-lime-200">
                <p className="text-lg font-bold text-lime-700">
                  {localEvents.filter(e => e.type === 'analytics_detection').length}
                </p>
                <p className="text-xs text-lime-600">Analytics Detected</p>
              </div>
              <div className="text-center p-3 bg-green-100 rounded-lg border border-green-200">
                <p className="text-lg font-bold text-green-700">
                  {localEvents.filter(e => e.status === 'success').length}
                </p>
                <p className="text-xs text-green-600">Successful Events</p>
              </div>
            </div>
          </>
        )}
      </CardContent>
    </Card>
  )
} 
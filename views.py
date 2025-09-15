from django.http import JsonResponse
from django.shortcuts import render
from .models import (
    AdmissionInfo, ExamSchedule, Event, Scholarship,
    LibraryInfo, HostelInfo, DepartmentContact, Syllabus
)

# ------------------------
# Intent keywords mapping
# ------------------------
INTENT_KEYWORDS = {
    'admission': ['admission', 'apply', 'register', 'enroll'],
    'exam': ['exam', 'schedule', 'test', 'timetable'],
    'event': ['event', 'fest', 'celebration', 'program', 'induction'],
    'scholarship': ['scholarship', 'grant', 'aid'],
    'library': ['library', 'books', 'read', 'reading'],
    'hostel': ['hostel', 'stay', 'room', 'accommodation'],
    'contact': ['contact', 'phone', 'email', 'department'],
    'syllabus': ['syllabus', 'subjects', 'curriculum', 'topics'],
}

# ------------------------
# Detect intent from message
# ------------------------
def detect_intent(message):
    for intent, keywords in INTENT_KEYWORDS.items():
        for word in keywords:
            if word in message:
                return intent
    return None

# ------------------------
# Home view (renders chat)
# ------------------------
def home(request):
    return render(request, 'chat.html')

# ------------------------
# Chatbot response view
# ------------------------
def get_response(request):
    user_message = request.GET.get('message', '').strip().lower()
    intent = detect_intent(user_message)

    if intent == 'admission':
        info = AdmissionInfo.objects.first()
        if info:
            return JsonResponse({
                'reply': f"📝 <strong>Admission Info:</strong><br>{info.message} <br><br>📅 <strong>Deadline:</strong> {info.deadline}<br>📄 <a href='{info.pdf.url}' target='_blank'>Download Prospectus</a>"
            })

    elif intent == 'exam':
        exams = ExamSchedule.objects.all()
        if exams:
            response = "📅 <strong>Exam Schedule:</strong><br>"
            for exam in exams:
                response += f"• {exam.subject} - {exam.date} - <a href='{exam.pdf.url}' target='_blank'>Download</a><br>"
            return JsonResponse({'reply': response})

    elif intent == 'event':
        events = Event.objects.all()
        if events:
            response = "🎉 <strong>Upcoming Events:</strong><br>"
            for event in events:
                response += f"• {event.name} on {event.date}: {event.details}<br>"
            return JsonResponse({'reply': response})

    elif intent == 'scholarship':
        scholarships = Scholarship.objects.all()
        if scholarships:
            response = "🎓 <strong>Scholarships:</strong><br>"
            for s in scholarships:
                response += f"• {s.name}: {s.description}<br>"
            return JsonResponse({'reply': response})

    elif intent == 'library':
        info = LibraryInfo.objects.first()
        if info:
            return JsonResponse({
                'reply': f"📚 <strong>Library Info:</strong><br><strong>Hours:</strong> {info.hours}<br><strong>Rules:</strong> {info.rules}"
            })

    elif intent == 'hostel':
        info = HostelInfo.objects.first()
        if info:
            return JsonResponse({'reply': f"🏠 <strong>Hostel Info:</strong><br>{info.details}"})

    elif intent == 'contact':
        contacts = DepartmentContact.objects.all()
        if contacts:
            response = "📞 <strong>Department Contacts:</strong><br>"
            for c in contacts:
                response += f"• {c.name} - {c.phone}, {c.email}<br>"
            return JsonResponse({'reply': response})

    elif intent == 'syllabus':
        syllabus = Syllabus.objects.all()
        if syllabus:
            response = "📘 <strong>Syllabus:</strong><br>"
            for s in syllabus:
                response += f"• {s.course_name} - <a href='{s.pdf.url}' target='_blank'>Download</a><br>"
            return JsonResponse({'reply': response})

    # Default fallback
    return JsonResponse({'reply': "🤖 Sorry, I couldn't understand your question. Please try again with a different query."})

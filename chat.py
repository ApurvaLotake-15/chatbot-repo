from .models import *

def get_response(message):
    msg = message.lower()

    if "admission" in msg:
        data = AdmissionInfo.objects.last()
        return f"Deadline: {data.deadline}\nNote: {data.message}\nProspectus: {data.pdf.url}"

    elif "exam" in msg:
        exams = ExamSchedule.objects.all()
        return "\n".join([f"{e.subject} - {e.date} - {e.pdf.url}" for e in exams])

    elif "event" in msg:
        events = Event.objects.all()
        return "\n".join([f"{e.name} on {e.date}" for e in events])

    elif "scholarship" in msg:
        scholarships = Scholarship.objects.all()
        return "\n".join([f"{s.name}: {s.description}" for s in scholarships])

    elif "library" in msg:
        lib = LibraryInfo.objects.last()
        return f"Hours: {lib.hours}\nRules: {lib.rules}"

    elif "hostel" in msg:
        hostel = HostelInfo.objects.last()
        return hostel.details

    elif "contact" in msg:
        contacts = DepartmentContact.objects.all()
        return "\n".join([f"{c.name}: {c.phone}, {c.email}" for c in contacts])

    elif "syllabus" in msg:
        syllabi = Syllabus.objects.all()
        return "\n".join([f"{s.course_name}: {s.pdf.url}" for s in syllabi])

    elif "complaint" in msg:
        return "Please use the complaint form to submit your issue."

    else:
        return "Sorry, I didn’t understand. Try keywords like 'admission', 'exam', 'library', etc."

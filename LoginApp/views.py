from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login
from django.shortcuts import render, redirect
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_http_methods
from RegistrationApp.models import StudentRegistration
from utility import generate_otp, send_otp_email, send_otp


def login(request):
    show_otp = request.session.get('otp_show', False)

    request.session['otp_show'] = False



    return render(request, 'LoginApp/login.html', {
        'show_otp': show_otp
    })


@ensure_csrf_cookie
@require_http_methods(["GET", "POST"])
def login_view(request):

    if request.method == "POST":

        login_type = request.POST.get("login_type")

        if login_type == "email":

            email = request.POST.get("email")
            password = request.POST.get("password")

            user = authenticate(request, username=email, password=password)

            if user is not None:
                auth_login(request, user)

                student = StudentRegistration.objects.filter(email=email).first()

                # ✅ SAVE IN SESSION (BEST PRACTICE)
                request.session['student_id'] = student.id if student else None

                # ✅ IMPORTANT: use redirect (NOT render)
                return redirect('DashboardApp:dashboard', id=student.id)

            else:
                messages.error(request, "Invalid email or password")

                # ---------------- OTP LOGIN ----------------

        elif login_type == "otp":

            identifier = request.POST.get("otp_login")  # ✅ FIXED


            otp = generate_otp()



            request.session['identifier'] = identifier

            if "@" in identifier:

                send_otp_email(email=identifier, otp=otp, catagory="login")
                print(identifier)
                message = "OTP sent to your email"
                request.session['otp'] = otp
                request.session['message'] = message
                request.session['otp_show'] = True

                request.session['otp_show'] = True

                return render(request, "LoginApp/login.html", {
                    "otp_show": True
                })



            else:

                message = "OTP sent to your mobile"
                request.session['otp'] = otp
                request.session['message'] = message
                request.session['otp_show'] = True
                identifier = "+91" + identifier
                request.session['otp_show'] = True

                request.session['identifier'] =  identifier

                send_otp(

                    phone_number=identifier,



                    otp=otp

                )

                return render(request, 'LoginApp/login.html', {

                    "otp_show": True

                })


    return render(request, "LoginApp/login.html")



def verify_otp2(request):

    if request.method == "POST":

        user_otp = request.POST.get('otp')
        session_otp = request.session.get('otp')
        identifier = request.session.get('identifier')

        print("user otp", user_otp)
        print("session otp", session_otp)
        print("identifier", identifier)

        if str(user_otp) == str(session_otp):

            print("Entered OTP correct")

            student = StudentRegistration.objects.filter(email=identifier).first()

            if not student:
                student = StudentRegistration.objects.filter(mobile=identifier).first()

            if student:

                # ✅ store session manually (this is your login system)
                request.session['student_id'] = student.id
                request.session['username'] = student.username


                print(student.mobile)

                return redirect('DashboardApp:dashboard', student.id)

            else:
                messages.error(request, "Student not found")

        else:
            messages.error(request, "Invalid OTP")

    return render(request, "LoginApp/login.html")
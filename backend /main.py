from flask import Flask, request, redirect, url_for

from interface.pages.main_page.main_page import MainPage
from services.certifications.certifications_service import CertificationsService

from utils.consts.FILE_PATH_STORAGE_CONSTS import FILE_PATH_CERTIFICATIONS

app = Flask(__name__)


@app.route("/")
def show_main_page():
    main_page = MainPage()
    return main_page.render()


@app.route("/certifications", methods=["POST"])
def save_certification():
    certification_name = request.form.get("certification_name")
    user_id = request.form.get("user_id")

    if not certification_name or not user_id:
        return redirect(url_for("show_main_page"))

    certifications_service = CertificationsService(FILE_PATH_CERTIFICATIONS)

    certifications_service.create_certification(
        certification_name,
        int(user_id)
    )

    return redirect(url_for("show_main_page"))


if __name__ == "__main__":
    app.run(debug=True)
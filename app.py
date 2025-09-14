from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Rule-based KYC Tier prediction
def predict_kyc_tier(pep_flag, sanctions_flag):
    if sanctions_flag == 1 or pep_flag == 1:
        return "High"
    else:
        return "Low"

# Rule-based risk rating function
def get_risk_rating(sanctions_flag, pep_flag, kyc_tier):
    if sanctions_flag == 1:
        return "High"
    elif pep_flag == 1 and kyc_tier in ["High", "Medium"]:
        return "High"
    elif pep_flag == 1 and kyc_tier == "Low":
        return "Medium"
    elif kyc_tier in ["Medium", "High"]:
        return "Medium"
    else:
        return "Low"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # Get form data
        customer_id = request.form["customer_id"]
        country = request.form["country"]
        pep_flag = int(request.form["pep_flag"])
        sanctions_flag = int(request.form["sanctions_flag"])
        onboarding_date = request.form["onboarding_date"]
        last_review_date = request.form["last_review_date"]

        # Predict KYC Tier
        kyc_tier = predict_kyc_tier(pep_flag, sanctions_flag)
        # Predict Risk
        risk = get_risk_rating(sanctions_flag, pep_flag, kyc_tier)

        # Redirect to result page with query parameters
        return redirect(url_for("result", kyc_tier=kyc_tier, risk=risk,
                                customer_id=customer_id, country=country,
                                pep_flag=pep_flag, sanctions_flag=sanctions_flag,
                                onboarding_date=onboarding_date,
                                last_review_date=last_review_date))

    return render_template("index.html")

@app.route("/result")
def result():
    # Get data from query parameters
    kyc_tier = request.args.get("kyc_tier")
    risk = request.args.get("risk")
    customer_id = request.args.get("customer_id")
    country = request.args.get("country")
    pep_flag = request.args.get("pep_flag")
    sanctions_flag = request.args.get("sanctions_flag")
    onboarding_date = request.args.get("onboarding_date")
    last_review_date = request.args.get("last_review_date")

    return render_template("result.html", kyc_tier=kyc_tier, risk=risk,
                           customer_id=customer_id, country=country,
                           pep_flag=pep_flag, sanctions_flag=sanctions_flag,
                           onboarding_date=onboarding_date,
                           last_review_date=last_review_date)

if __name__ == "__main__":
    app.run(debug=True)

# AquaRoot — final submission guide

## Required documentation
Use `AquaRoot-Project-Writeup.docx` as the required short write-up. Replace all team member placeholders with actual names (last name, first name, middle initial), keeping four or five members. The existing overview and objectives match the instructor's template.

## Demonstration
1. Home: AquaRoot implements Topic 6, Newton–Raphson for root-finding.
2. General Solver: enter x^2 - 4 (or coefficients 1, 0, -4), starting value 3, tolerance 0.0001, Step. Expect root 2 and four completed updates.
3. Enter cos(x)-x, initial guess 0.5. Expect 0.739085 and three updates.
4. Wastewater: default parameters, expect 13.920051 hours and six updates.
5. Show the function plot, iteration history, residual and CSV export.
6. Try x^2+1, initial guess 1, to show failure handling. No accepted root should appear.
7. Explain Step vs Residual vs Both. Step alone is not a guarantee of a small residual.

## Defense notes
- The application solves C(x)-T=0, where T is the user-selected concentration target, rather than minimizing concentration.
- Tank and river cases have closed-form solutions useful for checking the numerical solver. A sum of exponentials with distinct rates generally has no elementary closed-form inverse.
- All pages share one Newton–Raphson engine. The derivative determines the tangent update.
- The environmental scenarios are illustrative, not calibrated to measured data or regulatory standards.

## Final checks
- Confirm the selected method is unique in the class and confirm the classroom stopping rule.
- Run python -m pip install -r requirements.txt and python -m pytest -q.
- Launch python -m streamlit run app.py and repeat the demonstration on desktop and mobile.
- Record the actual test result; the historical 295-test result predates the review changes.
- Complete team names in the Word document before submission.

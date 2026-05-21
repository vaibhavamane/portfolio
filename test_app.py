"""
Comprehensive test suite for the Portfolio Flask application.
Tests cover: routing, HTML structure, SEO, accessibility, navigation,
sections, contact form elements, links, responsive design elements,
JavaScript functionality, and static assets.
"""
from app import app
import re


def run_tests():
    client = app.test_client()
    results = {"passed": 0, "failed": 0, "errors": []}

    def test(name, condition, detail=""):
        if condition:
            results["passed"] += 1
            print(f"  [PASS] {name}")
        else:
            results["failed"] += 1
            results["errors"].append(f"{name}: {detail}")
            print(f"  [FAIL] {name} -- {detail}")

    # =========================================
    # 1. ROUTING & RESPONSE TESTS
    # =========================================
    print("\n" + "=" * 60)
    print("1. ROUTING & RESPONSE TESTS")
    print("=" * 60)

    response = client.get("/")
    html = response.data.decode("utf-8")

    test("Home route returns 200", response.status_code == 200, f"Got {response.status_code}")
    test("Response is HTML", "text/html" in response.content_type, f"Got {response.content_type}")
    test("Response is not empty", len(html) > 0, "Empty response body")
    test("HTML has DOCTYPE", "<!DOCTYPE html>" in html, "Missing DOCTYPE declaration")
    test("HTML has lang attribute", 'lang="en"' in html, "Missing lang attribute for accessibility")

    # Test 404 for non-existent routes
    resp_404 = client.get("/nonexistent-page")
    test("Non-existent route returns 404", resp_404.status_code == 404, f"Got {resp_404.status_code}")

    # =========================================
    # 2. SEO & META TAGS
    # =========================================
    print("\n" + "=" * 60)
    print("2. SEO & META TAGS")
    print("=" * 60)

    test("Has <title> tag", "<title>" in html, "Missing title tag")
    test("Title is descriptive", "Vaibhav" in html and "<title>" in html, "Title doesn't contain name")
    
    # Check for commented-out meta tags (this is a bug)
    has_charset_active = '<meta charset="UTF-8">' in html and '<!--' not in html.split('<meta charset')[0][-10:]
    test("Meta charset is NOT commented out", has_charset_active, 
         "CRITICAL: <meta charset> and <meta viewport> are commented out on lines 4-5!")
    
    has_viewport = 'name="viewport"' in html
    test("Meta viewport is present and active", has_viewport and '<!--' not in html.split('viewport')[0][-20:],
         "CRITICAL: viewport meta tag is commented out — breaks mobile responsiveness!")

    # =========================================
    # 3. HTML STRUCTURE & SECTIONS
    # =========================================
    print("\n" + "=" * 60)
    print("3. HTML STRUCTURE & SECTIONS")
    print("=" * 60)

    sections = ["home", "about", "skills", "qualification", "projects", "contact"]
    for section in sections:
        test(f"Section '{section}' exists", f'id="{section}"' in html, f"Missing section #{section}")

    test("Has <nav> element", "<nav" in html, "Missing navigation")
    test("Has <footer> element", "<footer" in html, "Missing footer")
    test("Has <body> element", "<body" in html, "Missing body tag")
    test("Has closing </html> tag", "</html>" in html, "Missing closing html tag")

    # =========================================
    # 4. NAVIGATION TESTS
    # =========================================
    print("\n" + "=" * 60)
    print("4. NAVIGATION TESTS")
    print("=" * 60)

    nav_links = ["#home", "#about", "#skills", "#qualification", "#projects", "#contact"]
    for link in nav_links:
        test(f"Nav link to {link} exists", f'href="{link}"' in html, f"Missing nav link {link}")

    test("Has mobile menu button", 'id="mobile-menu-button"' in html, "Missing mobile menu toggle")
    test("Has mobile menu container", 'id="mobile-menu"' in html, "Missing mobile menu container")
    test("Mobile menu is hidden by default", 'id="mobile-menu" class="hidden' in html, 
         "Mobile menu should be hidden by default")
    test("Desktop menu uses lg:flex", 'lg:flex' in html, "Desktop menu missing lg:flex for responsiveness")

    # =========================================
    # 5. HERO SECTION
    # =========================================
    print("\n" + "=" * 60)
    print("5. HERO SECTION")
    print("=" * 60)

    test("Hero has name", "Vaibhav Amane" in html, "Name not found in hero")
    test("Hero has role title", "Developer" in html, "Role title missing")
    test("Hero has subtitle", "Data Analyst" in html, "Subtitle/description missing")
    test("Has profile image", 'Profile.png' in html, "Profile image missing")
    test("Has Contact Me CTA button", 'Contact Me' in html, "Missing CTA button")
    test("Has Download CV button", 'Download CV' in html, "Missing CV download button")
    test("CV links to PDF", 'Vaibhav_Amane_Resume.pdf' in html, "CV link doesn't point to PDF")
    test("LinkedIn link exists", 'linkedin.com/in/vaibhavamane' in html, "Missing LinkedIn link")
    test("GitHub link exists", 'github.com/vaibhavamane' in html, "Missing GitHub link")
    test("Email link exists", 'vaibhavamane05@gmail.com' in html, "Missing email link")

    # =========================================
    # 6. ABOUT SECTION
    # =========================================
    print("\n" + "=" * 60)
    print("6. ABOUT SECTION")
    print("=" * 60)

    test("About heading exists", "About Me" in html, "Missing About Me heading")
    test("About mentions work experience", "Algorisys" in html or "HUL" in html, 
         "Missing company/work mention")
    test("About mentions IBM Planning Analytics", "IBM Planning Analytics" in html, 
         "Missing key skill mention")
    test("About has Get In Touch link", "Get In Touch" in html, "Missing CTA in about section")

    # =========================================
    # 7. SKILLS SECTION
    # =========================================
    print("\n" + "=" * 60)
    print("7. SKILLS SECTION")
    print("=" * 60)

    skills = ["Excel", "Power BI", "Tableau", "SQL", "Python", "C++", "HTML5", "CSS3", "Bootstrap"]
    for skill in skills:
        test(f"Skill '{skill}' listed", skill in html, f"Missing skill: {skill}")

    test("Skill bars use proper CSS class", "skill-bar" in html, "Missing skill-bar CSS class")
    test("Skill progress bars exist", "skill-progress" in html, "Missing skill-progress CSS class")
    
    # Check skill bar widths are reasonable percentages
    skill_widths = re.findall(r'skill-progress.*?width:\s*(\d+)%', html)
    if skill_widths:
        for width in skill_widths:
            w = int(width)
            test(f"Skill bar width {w}% is valid (10-100%)", 10 <= w <= 100, 
                 f"Width {w}% is outside reasonable range")

    # =========================================
    # 8. QUALIFICATIONS SECTION
    # =========================================
    print("\n" + "=" * 60)
    print("8. QUALIFICATIONS SECTION")
    print("=" * 60)

    test("Has Education heading", "Education" in html, "Missing Education heading")
    test("Has B.E degree", "B.E" in html or "Computer Science" in html, "Missing degree info")
    test("Has college name", "Chhatrapati Shivaji" in html, "Missing college name")
    test("Has polytechnic", "Polytechnic" in html, "Missing polytechnic info")
    test("Has high school", "High School" in html, "Missing high school info")
    test("Timeline uses proper CSS class", "timeline-item" in html, "Missing timeline-item CSS class")

    # =========================================
    # 9. PROJECTS SECTION
    # =========================================
    print("\n" + "=" * 60)
    print("9. PROJECTS SECTION")
    print("=" * 60)

    projects = ["HR Analytics", "Bank Analysis", "L&T - DSA", "Bank Telemarketing", 
                "Python Projects", "Job Management System"]
    for project in projects:
        test(f"Project '{project}' listed", project in html, f"Missing project: {project}")

    test("Project cards use proper CSS class", "project-card" in html, "Missing project-card CSS class")
    test("Has View More on GitHub link", "View More on GitHub" in html, "Missing GitHub link")
    
    # Check all project links point to GitHub
    project_links = re.findall(r'href="(https://github\.com/vaibhavamane/[^"]*)"', html)
    test("Has multiple GitHub project links", len(project_links) >= 4, 
         f"Only found {len(project_links)} GitHub project links")

    # =========================================
    # 10. CONTACT SECTION
    # =========================================
    print("\n" + "=" * 60)
    print("10. CONTACT SECTION")
    print("=" * 60)

    test("Has contact form", 'id="contact-form"' in html, "Missing contact form")
    test("Form has name input", 'id="name"' in html, "Missing name input")
    test("Form has email input", 'id="email"' in html, "Missing email input")
    test("Form has subject input", 'id="subject"' in html, "Missing subject input")
    test("Form has message textarea", 'id="message"' in html, "Missing message textarea")
    test("Form has submit button", 'type="submit"' in html, "Missing submit button")
    test("Has form message container", 'id="form-message"' in html, "Missing form message element")
    test("Has phone number", "+91 8275578011" in html, "Missing phone number")
    test("Has email address in contact", "vaibhavamane05@gmail.com" in html, "Missing email")
    test("Has location", "Mumbai" in html, "Missing location info")
    test("Contact has LinkedIn social link", "linkedin" in html.lower(), "Missing LinkedIn in contact")
    test("Contact has GitHub social link", "github" in html.lower(), "Missing GitHub in contact")

    # =========================================
    # 11. FOOTER TESTS
    # =========================================
    print("\n" + "=" * 60)
    print("11. FOOTER TESTS")
    print("=" * 60)

    test("Footer has name", "Vaibhav Amane" in html, "Missing name in footer")
    test("Footer has copyright", "©" in html or "&copy;" in html, "Missing copyright symbol")
    test("Footer has navigation links", html.count('href="#home"') >= 2, 
         "Footer should duplicate main nav links")

    # =========================================
    # 12. JAVASCRIPT FUNCTIONALITY
    # =========================================
    print("\n" + "=" * 60)
    print("12. JAVASCRIPT FUNCTIONALITY")
    print("=" * 60)

    test("Has inline <script> block", "<script>" in html, "Missing JavaScript")
    test("Has mobile menu toggle JS", "mobile-menu-button" in html and "addEventListener" in html, 
         "Missing mobile menu toggle logic")
    test("Has back-to-top button", 'id="back-to-top"' in html, "Missing back-to-top button")
    test("Has back-to-top scroll listener", "pageYOffset" in html, "Missing scroll listener for back-to-top")
    test("Has form validation JS", "!name || !email || !message" in html, "Missing form validation")
    test("Has scroll-based active nav", "updateActiveNavLink" in html, 
         "Missing scroll-based navigation highlighting")
    
    # Check for theme toggle JS bug (elements are commented out but JS references them)
    has_theme_js = "themeToggle.addEventListener" in html
    has_theme_button = 'id="theme-toggle"' in html and '<!--' not in html.split('theme-toggle')[0][-30:]
    test("Theme toggle JS matches DOM elements",
         not has_theme_js or has_theme_button,
         "BUG: JS references theme-toggle and mobile-theme-toggle elements that are commented out in HTML! "
         "This causes a runtime error: Cannot read properties of null")

    # =========================================
    # 13. CSS & STYLING
    # =========================================
    print("\n" + "=" * 60)
    print("13. CSS & STYLING")
    print("=" * 60)

    test("Has Tailwind CSS CDN", "cdn.tailwindcss.com" in html, "Missing Tailwind CSS")
    test("Has Font Awesome CDN", "font-awesome" in html, "Missing Font Awesome")
    test("Has custom CSS variables", "--primary-color" in html, "Missing CSS custom properties")
    test("Has smooth scroll CSS", "scroll-behavior: smooth" in html, "Missing smooth scroll")
    test("Has hover animations on project cards", "transform 0.3s ease" in html, 
         "Missing project card animations")
    test("Has dark mode CSS class", ".dark-mode" in html, "Missing dark mode styles")

    # =========================================
    # 14. ACCESSIBILITY CHECKS
    # =========================================
    print("\n" + "=" * 60)
    print("14. ACCESSIBILITY CHECKS")
    print("=" * 60)

    test("Profile image has alt text", 'alt="Vaibhav Amane"' in html, "Missing alt text on profile image")
    test("Form labels have 'for' attributes", 'for="name"' in html and 'for="email"' in html, 
         "Missing label 'for' attributes")
    test("External links use target=_blank", 'target="_blank"' in html, "Missing target=_blank on external links")
    
    # Check all images have alt attributes
    img_tags = re.findall(r'<img[^>]*>', html)
    for img in img_tags:
        test(f"Image tag has alt attribute", 'alt=' in img, f"Missing alt: {img[:60]}...")

    # =========================================
    # 15. STATIC ASSETS REACHABILITY
    # =========================================
    print("\n" + "=" * 60)
    print("15. STATIC ASSETS REACHABILITY")
    print("=" * 60)

    # Test static file serving
    static_paths = [
        "/static/style.css",
        "/static/assets/img/Profile.png",
        "/static/assets/pdf/Vaibhav_Amane_Resume.pdf",
    ]
    for path in static_paths:
        resp = client.get(path)
        test(f"Static asset {path} is reachable", resp.status_code == 200, 
             f"Got {resp.status_code}")

    # =========================================
    # 16. FAVICON TESTS
    # =========================================
    print("\n" + "=" * 60)
    print("16. FAVICON TESTS")
    print("=" * 60)

    has_favicon_link = 'rel="icon"' in html and '<!--' not in html.split('rel="icon"')[0][-30:]
    test("Favicon link tags are active (not commented out)", has_favicon_link,
         "Favicon <link> tags are commented out (lines 14-17) — no favicon will display!")

    # =========================================
    # SUMMARY
    # =========================================
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    total = results["passed"] + results["failed"]
    print(f"\n  Total:  {total}")
    print(f"  Passed: {results['passed']}")
    print(f"  Failed: {results['failed']}")
    
    if results["errors"]:
        print(f"\n  FAILURES:")
        for err in results["errors"]:
            print(f"    >> {err}")

    print(f"\n  Pass Rate: {results['passed']/total*100:.1f}%\n")
    return results


#if __name__ == "__main__":
    #run_tests()

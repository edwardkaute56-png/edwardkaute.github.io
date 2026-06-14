try:
    import flet as ft
except Exception:
    # If flet is not installed in the environment, attempt to install it at runtime
    import sys, subprocess, importlib
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "flet"])
        ft = importlib.import_module("flet")
    except Exception:
        raise

# Match your EXACT filenames – note the typo 'matab' instead of 'matlab'
CERTIFICATES = [
    {"name": "MATLAB Onramp", "img": "certificates/matab_onramp.jpeg"},
    {"name": "Vectors & Matrices", "img": "certificates/vectors_matrices.jpeg"},
    {"name": "Solve First Order ODEs", "img": "certificates/odes.jpeg"},
    {"name": "Machine Learning Onramp", "img": "certificates/ml_onramp.jpeg"},
    {"name": "MATLAB Desktop Tools", "img": "certificates/desktop_tools.jpeg"},
    {"name": "Troubleshooting Scripts", "img": "certificates/troubleshooting.jpeg"},
    {"name": "Explore Data with Plots", "img": "certificates/data_plots.jpeg"},
]

DEVELOPMENT_EVIDENCE = [
    {"title": "Commit History", "img": "development evidence/commits_history.jpeg"},
    {"title": "Pull Request Logs", "img": "development evidence/pull_requests.jpeg"},
]

def main(page):
    page.title = "Edward T Kaute Portfolio"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#071739"
    page.scroll = "auto"
    page.padding = 20

    header = ft.Container(
        content=ft.Column([
            ft.Text("EDWARD T KAUTE", size=34, weight=ft.FontWeight.BOLD, color="white"),
            ft.Text("Computer Programming I | Web Portfolio 2026", size=18, color="#9bbcff"),
            ft.CircleAvatar(
                foreground_image_src="assets/profile.jpg",
                radius=60,
            ),
            ft.Text("Lead Developer • React Native Developer • Firebase Integration • Application Architecture", size=14, color="white70"),
        ]),
        padding=20, bgcolor="#0b2447", border_radius=20,
    )

    bio = ft.Container(
        content=ft.Column([
            ft.Text("Professional Bio", size=26, weight=ft.FontWeight.BOLD, color="white"),
            ft.Divider(color="white24"),
            ft.Text(
                "Edward T Kaute is a Computer Programming student and Lead Developer of the Load IQ Ball Mill Stress Analysis application. "
                "He was responsible for the React Native architecture, navigation system, Firebase Authentication integration, "
                "Firestore database connectivity, screen development, testing and debugging. "
                "His contribution ensured that the application met the technical and functional requirements of the project.",
                size=15, color="white70"
            ),
        ]),
        padding=20, bgcolor="#102c57", border_radius=20,
    )

    timeline = ft.Container(
        content=ft.Column([
            ft.Text("Project Timeline", size=26, weight=ft.FontWeight.BOLD, color="white"),
            ft.Divider(color="white24"),
            ft.Text("Week 1 - Project planning and architecture design", color="white70"),
            ft.Text("Week 2 - Firebase and Firestore configuration", color="white70"),
            ft.Text("Week 3 - Authentication screens implementation", color="white70"),
            ft.Text("Week 4 - Home and Calculate screens development", color="white70"),
            ft.Text("Week 5 - Results and History screens implementation", color="white70"),
            ft.Text("Week 6 - Navigation integration and testing", color="white70"),
            ft.Text("Week 7 - Bug fixing and optimization", color="white70"),
            ft.Text("Week 8 - Final deployment and documentation", color="white70"),
        ]),
        padding=20, bgcolor="#0b2447", border_radius=20,
    )

    contributions = ft.Container(
        content=ft.Column([
            ft.Text("Key Contributions", size=26, weight=ft.FontWeight.BOLD, color="white"),
            ft.Divider(color="white24"),

            ft.Text("React Native Architecture", size=18, weight=ft.FontWeight.BOLD, color="#9bbcff"),
            ft.Text(
                "Designed the project structure, component hierarchy and navigation architecture.",
                color="white70"
            ),

            ft.Text("Authentication System", size=18, weight=ft.FontWeight.BOLD, color="#9bbcff"),
            ft.Text(
                "Implemented Login and Register screens with Firebase Authentication.",
                color="white70"
            ),

            ft.Text("Application Screens", size=18, weight=ft.FontWeight.BOLD, color="#9bbcff"),
            ft.Text(
                "Developed Home, Calculate, Result and History screens.",
                color="white70"
            ),

            ft.Text("Firestore Integration", size=18, weight=ft.FontWeight.BOLD, color="#9bbcff"),
            ft.Text(
                "Implemented cloud database storage and retrieval functionality.",
                color="white70"
            ),

            ft.Text("Testing and Debugging", size=18, weight=ft.FontWeight.BOLD, color="#9bbcff"),
            ft.Text(
                "Performed testing, troubleshooting and optimization to improve reliability.",
                color="white70"
            ),
        ]),
        padding=20,
        bgcolor="#102c57",
        border_radius=20,
    )

    # Certificate images
    cert_cards = []
    for cert in CERTIFICATES:
        cert_cards.append(
            ft.Container(
                content=ft.Column([
                    ft.Text(cert["name"], size=16, weight=ft.FontWeight.BOLD, color="#9bbcff"),
                    ft.Image(src=cert["img"], width=400, height=None, fit="contain", border_radius=10),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=5),
                padding=10, bgcolor="#1a3a5f", border_radius=12,
            )
        )

    matlab = ft.Container(
        content=ft.Column([
            ft.Text("MATLAB Achievement Hub", size=26, weight=ft.FontWeight.BOLD, color="white"),
            ft.Divider(color="white24"),
            ft.Text("✅ 7 Certificates Completed (MathWorks Learning Center)", size=14, color="#9bbcff"),
            ft.GridView(controls=cert_cards, runs_count=2, spacing=10, run_spacing=10, max_extent=450),
            ft.Text("📂 All certificates are stored in the GitHub repository", size=12, color="white70"),
        ]),
        padding=20, bgcolor="#102c57", border_radius=20,
    )

    blog = ft.Container(
        content=ft.Column([
            ft.Text("Confidence in Concepts", size=26, weight=ft.FontWeight.BOLD, color="white"),
            ft.Divider(color="white24"),
            ft.Text("Understanding Firestore", size=20, weight=ft.FontWeight.BOLD, color="#9bbcff"),
            ft.Text("Firestore is a cloud NoSQL database...", color="white70"),
            ft.Text("Debugging & Problem Solving", size=20, weight=ft.FontWeight.BOLD, color="#9bbcff"),
            ft.Text("Debugging improves stability...", color="white70"),
            ft.Text("GitHub Collaboration", size=20, weight=ft.FontWeight.BOLD, color="#9bbcff"),
            ft.Text("GitHub for version control...", color="white70"),
        ]),
        padding=20, bgcolor="#0b2447", border_radius=20,
    )

    # Development evidence images
    development_cards = []
    for ev in DEVELOPMENT_EVIDENCE:
        development_cards.append(
            ft.Container(
                content=ft.Column([
                    ft.Text(ev["title"], size=16, weight=ft.FontWeight.BOLD, color="#9bbcff"),
                    ft.Image(src=ev["img"], width=400, height=None, fit="contain", border_radius=10),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=5),
                padding=10, bgcolor="#1a3a5f", border_radius=12,
            )
        )

    development = ft.Container(
        content=ft.Column([
            ft.Text("Development Evidence", size=26, weight=ft.FontWeight.BOLD, color="white"),
            ft.Divider(color="white24"),
            ft.Text("📸 Evidence of development activities and project contributions:", size=16, color="white70"),
            ft.ResponsiveRow(development_cards, spacing=20, run_spacing=20),
            ft.Text("• Developed authentication and navigation systems", color="white70"),
            ft.Text("• Implemented Firestore database integration", color="white70"),
            ft.Text("• Created core application screens", color="white70"),
            ft.Text("Impact Summary: Delivered the core technical implementation of Load IQ", color="white70"),
        ]),
        padding=20, bgcolor="#102c57", border_radius=20,
    )

    footer = ft.Container(content=ft.Text("© 2026 Edward T Kaute", color="white54", size=12), padding=20)

    page.add(
        header, ft.Container(height=15),
        bio, ft.Container(height=15),
        timeline, ft.Container(height=15),
        matlab, ft.Container(height=15),
        blog, ft.Container(height=15),
        development, ft.Container(height=20),
        footer,
    )

contributions = ft.Container(
    content=ft.Column([
        ft.Text("Key Contributions", size=26, weight=ft.FontWeight.BOLD, color="white"),
        ft.Divider(color="white24"),

        ft.Text("React Native Architecture", size=18, weight=ft.FontWeight.BOLD, color="#9bbcff"),
        ft.Text(
            "Designed the project structure, component hierarchy and navigation architecture.",
            color="white70"
        ),

        ft.Text("Authentication System", size=18, weight=ft.FontWeight.BOLD, color="#9bbcff"),
        ft.Text(
            "Implemented Login and Register screens with Firebase Authentication.",
            color="white70"
        ),

        ft.Text("Application Screens", size=18, weight=ft.FontWeight.BOLD, color="#9bbcff"),
        ft.Text(
            "Developed Home, Calculate, Result and History screens.",
            color="white70"
        ),

        ft.Text("Firestore Integration", size=18, weight=ft.FontWeight.BOLD, color="#9bbcff"),
        ft.Text(
            "Implemented cloud database storage and retrieval functionality.",
            color="white70"
        ),

        ft.Text("Testing and Debugging", size=18, weight=ft.FontWeight.BOLD, color="#9bbcff"),
        ft.Text(
            "Performed testing, troubleshooting and optimization to improve reliability.",
            color="white70"
        ),
    ]),
    padding=20,
    bgcolor="#102c57",
    border_radius=20,
)
ft.app(target=main)
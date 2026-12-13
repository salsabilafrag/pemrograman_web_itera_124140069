from setuptools import find_packages, setup

setup(
    name="perpustakaan",
    version="1.0",
    packages=find_packages(exclude=["tests"]),
    python_requires=">=3.10",
    install_requires=[
        "pyramid>=2.0,<3",
        "waitress>=3.0",
        "plaster_pastedeploy",
        "setuptools<81",  # Pyramid 2.0 masih memakai pkg_resources
        "SQLAlchemy>=2.0,<3",
        "psycopg[binary]>=3.1",
        "alembic>=1.13",
        "marshmallow>=3.20,<5",
        "python-dotenv",
    ],
    extras_require={"testing": ["pytest", "webtest"]},
    entry_points={"paste.app_factory": ["main = app:main"]},
)

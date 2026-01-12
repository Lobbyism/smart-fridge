from setuptools import find_packages, setup
setup(
    name="app",
    packages=find_packages(),
    install_requires=[
        "dagster",
        "dagster_duckdb_pandas",
        "dagster_duckdb",
        "dagster-cloud",
        "Faker==18.4.0",
        "matplotlib",
        "pandas",
        "pytz",
        "requests",
        "python-dotenv==1.0.0",
    ],
    extras_require={
        "dev": ["dagster-webserver"]
    }
)

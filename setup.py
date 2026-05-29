from setuptools import setup, find_packages


setup(
    name='degreesconv',
    version='1.0.0',
    packages=find_packages(),
    entry_points={
        'console_scripts': [
            'degreesconv=src/degreesconv.__main__:main',
        ],
    },
)
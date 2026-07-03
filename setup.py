from setuptools import setup, find_packages

setup(
    name='erbs_simplified_api',
    version='0.1.0',
    packages=find_packages(),
    description='Open-Source API of Eternal Return',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    author='TherisDev',
    author_email='therisdev@gmail.com',
    url='https://github.com/TherisDev/EternalReturn-Public-Api',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
)
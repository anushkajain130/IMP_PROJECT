from setuptools import setup, find_packages

setup(
    name='feynlist',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'pandas',
        'matplotlib',
        'tkcalendar',
    ],
    entry_points={
        'console_scripts': [
            'feynlist = FeynList.feynlist:main',
        ],
    },
    author='Abeeb Awotunde',
    author_email='awotundeabeeb17@gmail.com',
    description='FeynList is a task management application designed to streamline your workflow.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/abeeb-cloud/FeynList',
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',  # Choose a license
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
    ],
)

from setuptools import setup, find_packages

setup(
    name='feynlist',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        # List your dependencies here, for example:
        # 'requests',
        # 'numpy>=1.20',
    ],
    entry_points={
        'console_scripts': [
            'feynlist = FeynList.feynlist:main',
        ],
    },
    author='Your Name',
    author_email='your.email@example.com',
    description='A short description of your project',
    long_description=open('README.md').read(),  # Assuming you have a README.md
    long_description_content_type='text/markdown',
    url='https://github.com/yourusername/FeynList',  # Replace with your project's URL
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

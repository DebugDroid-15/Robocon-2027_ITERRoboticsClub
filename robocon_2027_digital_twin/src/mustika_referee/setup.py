from setuptools import find_packages, setup

package_name = "mustika_referee"

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="MUSTIKA Engineering",
    maintainer_email="engineering@mustika-robocon.local",
    description="Competition scenarios, versioned rules, and auditable referee system.",
    license="Apache-2.0",
)

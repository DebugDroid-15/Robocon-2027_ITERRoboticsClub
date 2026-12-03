from setuptools import find_packages, setup

package_name = "mustika_control"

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
    maintainer="ITER Robotics Clubs - Robocon 2027",
    maintainer_email="robotics@iter.ac.in",
    description="Control, arbitration, watchdog, e-stop, and safety supervision for BR-27 and TR-27.",
    license="TBD",
    tests_require=["pytest"],
)

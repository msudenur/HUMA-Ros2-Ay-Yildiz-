import os
from glob import glob
from setuptools import setup

package_name = 'ay_yildiz'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
(os.path.join('share', package_name, 'launch'),
        glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='sude',
    maintainer_email='msudenur.kus552@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
              'ilk_node = ay_yildiz.ilk_node:main',
              'hareket_node = ay_yildiz.hareket_node:main',
              'konum_node = ay_yildiz.konum_node:main',
              'daire_node = ay_yildiz.daire_node:main',
              'hilal_node = ay_yildiz.hilal_node:main', 
              'yildiz_node = ay_yildiz.yildiz_node:main',
              'rota_node = ay_yildiz.rota_node:main',
    ],
    },
)

# sdk_version_check.py
from conan.errors import ConanInvalidConfiguration
from conan.tools.scm import Version
import os

def post_validate(conanfile):
    conanfile.output.info("Check SIFLI_SDK_VERSION")
    required_sdk_version = getattr(conanfile, "required_sdk_version", None)
    if required_sdk_version:
        sdk_ver = os.getenv("SIFLI_SDK_VERSION")
        if not sdk_ver:
            raise ConanInvalidConfiguration("SIFLI_SDK_VERSION not set")
        sdk_ver = Version(sdk_ver)
        if not sdk_ver.in_range(required_sdk_version):
            raise ConanInvalidConfiguration(f"Requires SDK '{required_sdk_version}', Found '{sdk_ver}'")

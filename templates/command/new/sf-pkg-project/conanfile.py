from conan import ConanFile

class {{name.replace('-', ' ').title().replace(' ', '')}}Project(ConanFile):
    name = "{{name}}"
    version = "{{version|default('0.1.0')}}"

    support_sdk_version = "{{support_sdk_version|default('^2.4')}}"
    package_type = "application"

    requires = (
        # "core-lib/1.0.0",
    )

    generators = (
        "SConsDeps",
        "KconfigDeps",
    )

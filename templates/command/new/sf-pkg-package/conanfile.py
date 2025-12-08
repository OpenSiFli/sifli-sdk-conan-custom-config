from conan import ConanFile

class {{name.replace('-', ' ').title().replace(' ', '')}}Recipe(ConanFile):
    name = "{{name}}"
    version = "{{version|default('0.1.0')}}"

    license = "{{license|default('Apache-2.0')}}"
    user = "{{user}}"
    author = "{{author|default(user)}}"
    url = "<Package recipe repository url here, for issues about the package>"
    homepage = "<Package homepage here>"
    description = "<Description of hello package here>"
    topics = ("<Put some tag here>", "<here>", "<and here>")

    support_sdk_version = "{{support_sdk_version|default('^2.4')}}"

    # Sources are located in the same place as this recipe, copy them to the recipe
    exports_sources = "*"

    python_requires = "sf-pkg-base/[^1.0]@sifli"
    python_requires_extend = "sf-pkg-base.SourceOnlyBase"

    def requirements(self):
        # add your package dependencies here, for example:
        # self.requires("fmt/8.1.1")
        pass

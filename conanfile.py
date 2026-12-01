import os

from conan import ConanFile
from conan.tools.build import check_min_cppstd
from conan.tools.files import copy


class MultichainAddressValidatorConan(ConanFile):
    name = "multichain-address-validator"
    version = "1.0.0"
    description = (
        "Header-only C++17 library for validating multi-chain cryptocurrency "
        "wallet addresses, memo/destination tag rules and address poisoning."
    )
    license = "MIT"
    url = "https://github.com/jcar87/multichain-address-validator-cpp"
    homepage = "https://allswap.io"
    topics = ("blockchain", "cryptocurrency", "address", "validation", "header-only")
    package_type = "header-library"
    settings = "os", "arch", "compiler", "build_type"

    # Sources are taken in-place from the repository containing this recipe
    exports_sources = "include/*", "LICENSE"

    def layout(self):
        # In-place sources: headers live under include/ in the source folder
        self.cpp.source.includedirs = ["include"]

    def validate(self):
        check_min_cppstd(self, 17)

    def package_id(self):
        self.info.clear()

    def build(self):
        pass

    def package(self):
        copy(self, "LICENSE", src=self.source_folder,
             dst=os.path.join(self.package_folder, "licenses"))
        copy(self, "*.hpp", src=os.path.join(self.source_folder, "include"),
             dst=os.path.join(self.package_folder, "include"))

    def package_info(self):
        self.cpp_info.bindirs = []
        self.cpp_info.libdirs = []
        self.cpp_info.set_property("cmake_file_name", "multichain_address_validator")
        self.cpp_info.set_property(
            "cmake_target_name", "multichain_address_validator::multichain_address_validator"
        )

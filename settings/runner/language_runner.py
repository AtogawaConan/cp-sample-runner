from __future__ import annotations

import os
from pathlib import Path
import subprocess
import xml.sax.saxutils


LANGUAGES = {
    "c": [".c"],
    "cpp": [".cpp", ".cc", ".cxx"],
    "python": [".py"],
    "javascript": [".js", ".mjs"],
    "java": [".java"],
    "rust": [".rs"],
    "go": [".go"],
    "csharp": [".cs"],
    "kotlin": [".kt"],
    "ruby": [".rb"],
    "swift": [".swift"],
}


def detect_language(source: Path, configured: str | None = None) -> str:
    if configured and configured != "auto":
        if configured not in LANGUAGES:
            raise RuntimeError(f"未対応の言語です: {configured}")
        return configured
    for name, extensions in LANGUAGES.items():
        if source.suffix.lower() in extensions:
            return name
    raise RuntimeError(f"言語を判定できません: {source.suffix}。language に対応言語を指定してください。")


def build_program(language: str, source: Path, build_dir: Path,
                  workspace: Path, library_dirs: list[str]) -> list[str]:
    build_dir.mkdir(parents=True, exist_ok=True)
    executable = build_dir / ("solution.exe" if os.name == "nt" else "solution")
    if language in ("c", "cpp"):
        include_args = []
        for item in library_dirs:
            include_path = (workspace / item).resolve()
            if not include_path.is_dir():
                raise RuntimeError(f"ライブラリフォルダーがありません: {include_path}")
            include_args.extend(["-I", str(include_path)])
        if language == "c":
            command = ["gcc", "-std=c17", "-O2", "-g", "-Wall", "-Wextra",
                       "-Wshadow", "-fsanitize=address,undefined", "-fno-omit-frame-pointer",
                       *include_args, str(source), "-o", str(executable)]
        else:
            command = ["g++", "-std=gnu++20", "-O2", "-g", "-Wall", "-Wextra",
                       "-Wshadow", "-fsanitize=address,undefined", "-fno-omit-frame-pointer",
                       *include_args, str(source), "-o", str(executable)]
        run_command = [str(executable)]
    elif language == "python":
        return ["python3", str(source)]
    elif language == "javascript":
        return ["node", str(source)]
    elif language == "java":
        command = ["javac", "-d", str(build_dir), str(source)]
        run_command = ["java", "-cp", str(build_dir), source.stem]
    elif language == "rust":
        command = ["rustc", "-O", str(source), "-o", str(executable)]
        run_command = [str(executable)]
    elif language == "go":
        command = ["go", "build", "-o", str(executable), str(source)]
        run_command = [str(executable)]
    elif language == "csharp":
        project = build_dir / "CPSampleRunner.csproj"
        source_path = xml.sax.saxutils.escape(str(source.resolve()), {'"': '&quot;'})
        project.write_text(
            '<Project Sdk="Microsoft.NET.Sdk">\\n'
            '  <PropertyGroup>\\n'
            '    <OutputType>Exe</OutputType>\\n'
            '    <TargetFramework>net9.0</TargetFramework>\\n'
            '    <ImplicitUsings>enable</ImplicitUsings>\\n'
            '    <Nullable>disable</Nullable>\\n'
            '  </PropertyGroup>\\n'
            '  <ItemGroup>\\n'
            f'    <Compile Include="{source_path}" Link="Program.cs" />\\n'
            '  </ItemGroup>\\n'
            '</Project>\\n',
            encoding="utf-8",
        )
        output_dir = build_dir / "out"
        command = ["dotnet", "build", str(project), "-c", "Release", "-o",
                   str(output_dir), "--nologo"]
        run_command = ["dotnet", str(output_dir / "CPSampleRunner.dll")]
    elif language == "kotlin":
        jar = build_dir / "solution.jar"
        command = ["kotlinc", str(source), "-include-runtime", "-d", str(jar)]
        run_command = ["java", "-jar", str(jar)]
    elif language == "ruby":
        return ["ruby", str(source)]
    elif language == "swift":
        command = ["swiftc", "-O", str(source), "-o", str(executable)]
        run_command = [str(executable)]
    else:
        raise RuntimeError(f"未対応の言語です: {language}")
    result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        print("[COMPILE ERROR]")
        print(result.stderr.rstrip())
        raise RuntimeError("ビルドに失敗しました。")
    return run_command


def run_program(command: list[str], sample_input: str, timeout: float) -> tuple[str, str, int, bool]:
    env = os.environ.copy()
    env["ASAN_OPTIONS"] = "detect_leaks=0"
    env["UBSAN_OPTIONS"] = "print_stacktrace=1"
    try:
        result = subprocess.run(command, input=sample_input, capture_output=True, text=True,
                                encoding="utf-8", errors="replace", timeout=timeout, env=env)
    except subprocess.TimeoutExpired as error:
        output = error.stdout or ""
        if isinstance(output, bytes):
            output = output.decode("utf-8", errors="replace")
        return output, "実行時間制限を超えました。", -1, True
    return result.stdout, result.stderr, result.returncode, False

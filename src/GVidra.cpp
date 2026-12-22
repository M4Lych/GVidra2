#include <pl/Mod.hpp>

#include <android/log.h>

#include <filesystem>
#include <fstream>
#include <string_view>
#include <system_error>

#ifndef GVIDRA_VERSION
#define GVIDRA_VERSION "0.1.0"
#endif

namespace {

constexpr char kLogTag[] = "GVidra";
constexpr std::string_view kDefaultConfig = R"json({
  "schemaVersion": 1,
  "video": {
    "enabled": false,
    "file": "gauss.mp4",
    "loop": true,
    "muted": true
  },
  "render": {
    "enabled": false,
    "target": "main_menu",
    "fit": "cover",
    "targetFps": 30
  },
  "decoder": {
    "maxWidth": 1280,
    "maxHeight": 720
  }
}
)json";

void logInfo(const char* message) {
    __android_log_print(ANDROID_LOG_INFO, kLogTag, "%s", message);
}

void logError(const char* message) {
    __android_log_print(ANDROID_LOG_ERROR, kLogTag, "%s", message);
}

class GVidraMod final {
public:
    bool load(ll::mod::ModContext& context) {
        const std::filesystem::path configDirectory = context.configDir();
        std::error_code error;
        std::filesystem::create_directories(configDirectory, error);
        if (error) {
            __android_log_print(ANDROID_LOG_ERROR, kLogTag,
                                "Cannot create config directory: %s", error.message().c_str());
            return false;
        }

        const std::filesystem::path configPath = configDirectory / "config.json";
        const bool configExists = std::filesystem::exists(configPath, error);
        if (error) {
            __android_log_print(ANDROID_LOG_ERROR, kLogTag,
                                "Cannot inspect config path: %s", error.message().c_str());
            return false;
        }

        if (!configExists) {
            std::ofstream configFile(configPath, std::ios::binary | std::ios::out);
            if (!configFile) {
                logError("Cannot create default config file.");
                return false;
            }
            configFile << kDefaultConfig << '\n';
            configFile.flush();
            if (!configFile) {
                logError("Failed writing default config file.");
                return false;
            }
        }

        __android_log_print(ANDROID_LOG_INFO, kLogTag,
                            "GVidra %s loaded. Config: %s",
                            GVIDRA_VERSION, configPath.string().c_str());
        logInfo("Bootstrap loaded; video playback and Minecraft rendering are disabled.");
        return true;
    }

    bool enable(ll::mod::ModContext&) {
        logInfo("GVidra enabled. No game hooks or render callbacks are registered.");
        return true;
    }

    bool disable(ll::mod::ModContext&) {
        logInfo("GVidra disabled.");
        return true;
    }

    bool unload(ll::mod::ModContext&) {
        logInfo("GVidra unloaded.");
        return true;
    }
};

} // namespace

PL_REGISTER_MOD(GVidraMod, GVidraMod{})

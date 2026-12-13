package dev.meshmobbridge;

import org.slf4j.Logger;

import com.mojang.logging.LogUtils;

import net.neoforged.fml.common.Mod;

/** NeoForge entry point. The entity preview renderer is the next milestone. */
@Mod(MeshMobBridgeMod.MOD_ID)
public final class MeshMobBridgeMod {
    public static final String MOD_ID = "meshmobbridge";
    public static final Logger LOGGER = LogUtils.getLogger();

    public MeshMobBridgeMod() {
        LOGGER.info("Mesh Mob Bridge runtime loaded; mesh preview support is under development.");
    }
}

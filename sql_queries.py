SQL_QUERIES_RAW = {
    "patrons" : """
        SELECT COALESCE(amberPatronTick, sapphirePatronTick) as tick, amberPatronHealth, amberPatronState, amberPatronPhase, sapphirePatronHealth, sapphirePatronState, sapphirePatronPhase FROM
        (
            (SELECT tick AS amberPatronTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as amberPatronHealth, \"m_lifeState\" as amberPatronState, \"m_ePhase\" as amberPatronPhase FROM CNPC_Boss_Tier3 WHERE (\"m_iTeamNum\" = 2)) FULL OUTER JOIN
            (SELECT tick AS sapphirePatronTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as sapphirePatronHealth, \"m_lifeState\" as sapphirePatronState, \"m_ePhase\" as sapphirePatronPhase FROM CNPC_Boss_Tier3 WHERE (\"m_iTeamNum\" = 3)) ON amberPatronTick=sapphirePatronTick 
        )
    """,

    "lane_guardians" : """
        SELECT COALESCE(yellowLGTick, blueLGTick, greenLGTick) as tick, sapphireYellowLGHealth, amberYellowLGHealth, sapphireBlueLGHealth, amberBlueLGHealth, sapphireGreenLGHealth, amberGreenLGHealth FROM
            (SELECT COALESCE(sapphireYellowLGTick, amberYellowLGTick) as yellowLGTick, sapphireYellowLGHealth, amberYellowLGHealth FROM
                (
                    (SELECT tick AS sapphireYellowLGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as sapphireYellowLGHealth FROM CNPC_TrooperBoss WHERE (\"m_iTeamNum\" = 3 AND \"m_iLane\" = 1)) 
                        FULL OUTER JOIN
                    (SELECT tick AS amberYellowLGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as amberYellowLGHealth FROM CNPC_TrooperBoss WHERE (\"m_iTeamNum\" = 2 AND \"m_iLane\" = 1))
                        ON amberYellowLGTick=sapphireYellowLGTick
                )
            ) FULL OUTER JOIN
            (SELECT COALESCE(sapphireBlueLGTick, amberBlueLGTick) as blueLGTick, sapphireBlueLGHealth, amberBlueLGHealth FROM
                (
                    (SELECT tick AS sapphireBlueLGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as sapphireBlueLGHealth FROM CNPC_TrooperBoss WHERE (\"m_iTeamNum\" = 3 AND \"m_iLane\" = 4))
                        FULL OUTER JOIN
                    (SELECT tick AS amberBlueLGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as amberBlueLGHealth FROM CNPC_TrooperBoss WHERE (\"m_iTeamNum\" = 2 AND \"m_iLane\" = 4))
                        ON amberBlueLGTick=sapphireBlueLGTick
                )
            ) ON yellowLGTick=blueLGTick FULL OUTER JOIN
            (SELECT COALESCE(sapphireGreenLGTick, amberGreenLGTick) as greenLGTick, sapphireGreenLGHealth, amberGreenLGHealth FROM
                (
                    (SELECT tick AS sapphireGreenLGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as sapphireGreenLGHealth FROM CNPC_TrooperBoss WHERE (\"m_iTeamNum\" = 3 AND \"m_iLane\" = 6))
                        FULL OUTER JOIN
                    (SELECT tick AS amberGreenLGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as amberGreenLGHealth FROM CNPC_TrooperBoss WHERE (\"m_iTeamNum\" = 2 AND \"m_iLane\" = 6)) 
                        ON amberGreenLGTick=sapphireGreenLGTick)
            ) ON blueLGTick=greenLGTick
    """,
    
    "walkers" : """
        SELECT COALESCE(yellowWalkerTick, blueWalkerTick, greenWalkerTick) as tick, sapphireYellowWalkerHealth, amberYellowWalkerHealth, sapphireBlueWalkerHealth, amberBlueWalkerHealth, sapphireGreenWalkerHealth, amberGreenWalkerHealth FROM
            (SELECT COALESCE(sapphireYellowWalkerTick, amberYellowWalkerTick) as yellowWalkerTick, sapphireYellowWalkerHealth, amberYellowWalkerHealth FROM
            (
                (SELECT tick AS sapphireYellowWalkerTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as sapphireYellowWalkerHealth FROM CNPC_Boss_Tier2 WHERE (\"m_iTeamNum\" = 3 AND \"m_iLane\" = 1)) FULL OUTER JOIN
                (SELECT tick AS amberYellowWalkerTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as amberYellowWalkerHealth FROM CNPC_Boss_Tier2 WHERE (\"m_iTeamNum\" = 2 AND \"m_iLane\" = 1)) ON amberYellowWalkerTick=sapphireYellowWalkerTick
            )) FULL OUTER JOIN
            (SELECT COALESCE(sapphireBlueWalkerTick, amberBlueWalkerTick) as blueWalkerTick, sapphireBlueWalkerHealth, amberBlueWalkerHealth FROM
            (
                (SELECT tick AS sapphireBlueWalkerTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as sapphireBlueWalkerHealth FROM CNPC_Boss_Tier2 WHERE (\"m_iTeamNum\" = 3 AND \"m_iLane\" = 4)) FULL OUTER JOIN
                (SELECT tick AS amberBlueWalkerTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as amberBlueWalkerHealth FROM CNPC_Boss_Tier2 WHERE (\"m_iTeamNum\" = 2 AND \"m_iLane\" = 4)) ON amberBlueWalkerTick=sapphireBlueWalkerTick)) ON yellowWalkerTick=blueWalkerTick FULL OUTER JOIN
            (SELECT COALESCE(sapphireGreenWalkerTick, amberGreenWalkerTick) as greenWalkerTick, sapphireGreenWalkerHealth, amberGreenWalkerHealth FROM
            (
                (SELECT tick AS sapphireGreenWalkerTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as sapphireGreenWalkerHealth FROM CNPC_Boss_Tier2 WHERE (\"m_iTeamNum\" = 3 AND \"m_iLane\" = 6)) FULL OUTER JOIN
                (SELECT tick AS amberGreenWalkerTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as amberGreenWalkerHealth FROM CNPC_Boss_Tier2 WHERE (\"m_iTeamNum\" = 2 AND \"m_iLane\" = 6)) ON amberGreenWalkerTick=sapphireGreenWalkerTick)) ON blueWalkerTick=greenWalkerTick
            """,

            "base_guardians" : """
        SELECT COALESCE(yellowBGTick, blueBGTick, greenBGTick) as tick, sapphireYellowLeftBGHealth, sapphireYellowRightBGHealth, amberYellowLeftBGHealth, amberYellowRightBGHealth, sapphireBlueLeftBGHealth, sapphireBlueRightBGHealth, amberBlueLeftBGHealth, amberBlueRightBGHealth, sapphireGreenLeftBGHealth, sapphireGreenRightBGHealth, amberGreenLeftBGHealth, amberGreenRightBGHealth FROM
            (SELECT COALESCE(sapphireYellowLeftBGTick, sapphireYellowRightBGTick, amberYellowLeftBGTick, amberYellowRightBGTick) as yellowBGTick, sapphireYellowLeftBGHealth, sapphireYellowRightBGHealth, amberYellowLeftBGHealth, amberYellowRightBGHealth FROM
            (
                (SELECT tick AS sapphireYellowLeftBGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as sapphireYellowLeftBGHealth FROM CNPC_BarrackBoss WHERE (\"m_iTeamNum\" = 3 AND \"m_iLane\" = 1 AND \"CBodyComponent__m_vecY\" < 500)) 
                    FULL OUTER JOIN
                (SELECT tick AS sapphireYellowRightBGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as sapphireYellowRightBGHealth FROM CNPC_BarrackBoss WHERE (\"m_iTeamNum\" = 3 AND \"m_iLane\" = 1 AND \"CBodyComponent__m_vecY\" > 500)) 
                    ON sapphireYellowLeftBGTick=sapphireYellowRightBGTick FULL OUTER JOIN
                (SELECT tick AS amberYellowLeftBGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as amberYellowLeftBGHealth FROM CNPC_BarrackBoss WHERE (\"m_iTeamNum\" = 2 AND \"m_iLane\" = 1 AND \"CBodyComponent__m_vecY\" < 500)) 
                    ON amberYellowLeftBGTick=sapphireYellowRightBGTick FULL OUTER JOIN
                (SELECT tick AS amberYellowRightBGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as amberYellowRightBGHealth FROM CNPC_BarrackBoss WHERE (\"m_iTeamNum\" = 2 AND \"m_iLane\" = 1 AND \"CBodyComponent__m_vecY\" > 500)) 
                    ON amberYellowLeftBGTick=amberYellowRightBGTick
            )) FULL OUTER JOIN
            (SELECT COALESCE(sapphireBlueLeftBGTick, sapphireBlueRightBGTick, amberBlueLeftBGTick, amberBlueRightBGTick) as blueBGTick, sapphireBlueLeftBGHealth, sapphireBlueRightBGHealth, amberBlueLeftBGHealth, amberBlueRightBGHealth FROM
            (
                (SELECT tick AS sapphireBlueLeftBGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as sapphireBlueLeftBGHealth FROM CNPC_BarrackBoss WHERE (\"m_iTeamNum\" = 3 AND \"m_iLane\" = 4 AND \"CBodyComponent__m_vecX\" < 200)) 
                    FULL OUTER JOIN
                (SELECT tick AS sapphireBlueRightBGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as sapphireBlueRightBGHealth FROM CNPC_BarrackBoss WHERE (\"m_iTeamNum\" = 3 AND \"m_iLane\" = 4 AND \"CBodyComponent__m_vecX\" > 200)) 
                    ON sapphireBlueLeftBGTick=sapphireBlueRightBGTick FULL OUTER JOIN
                (SELECT tick AS amberBlueLeftBGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as amberBlueLeftBGHealth FROM CNPC_BarrackBoss WHERE (\"m_iTeamNum\" = 2 AND \"m_iLane\" = 4 AND \"CBodyComponent__m_vecX\" < 700)) 
                    ON amberBlueLeftBGTick=sapphireBlueRightBGTick FULL OUTER JOIN
                (SELECT tick AS amberBlueRightBGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as amberBlueRightBGHealth FROM CNPC_BarrackBoss WHERE (\"m_iTeamNum\" = 2 AND \"m_iLane\" = 4 AND \"CBodyComponent__m_vecX\" > 700)) 
                    ON amberBlueLeftBGTick=amberBlueRightBGTick
            )) ON yellowBGTick=blueBGTick FULL OUTER JOIN
            (SELECT COALESCE(sapphireGreenLeftBGTick, sapphireGreenRightBGTick, amberGreenLeftBGTick, amberGreenRightBGTick) as greenBGTick, sapphireGreenLeftBGHealth, sapphireGreenRightBGHealth, amberGreenLeftBGHealth, amberGreenRightBGHealth FROM
            (
                (SELECT tick AS sapphireGreenLeftBGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as sapphireGreenLeftBGHealth FROM CNPC_BarrackBoss WHERE (\"m_iTeamNum\" = 3 AND \"m_iLane\" = 6 AND \"CBodyComponent__m_vecY\" < 500)) 
                    FULL OUTER JOIN
                (SELECT tick AS sapphireGreenRightBGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as sapphireGreenRightBGHealth FROM CNPC_BarrackBoss WHERE (\"m_iTeamNum\" = 3 AND \"m_iLane\" = 6 AND \"CBodyComponent__m_vecY\" > 500)) 
                    ON sapphireGreenLeftBGTick=sapphireGreenRightBGTick FULL OUTER JOIN
                (SELECT tick AS amberGreenLeftBGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as amberGreenLeftBGHealth FROM CNPC_BarrackBoss WHERE (\"m_iTeamNum\" = 2 AND \"m_iLane\" = 6 AND \"CBodyComponent__m_vecY\" < 500)) 
                    ON amberGreenLeftBGTick=sapphireGreenRightBGTick FULL OUTER JOIN
                (SELECT tick AS amberGreenRightBGTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as amberGreenRightBGHealth FROM CNPC_BarrackBoss WHERE (\"m_iTeamNum\" = 2 AND \"m_iLane\" = 6 AND \"CBodyComponent__m_vecY\" > 500)) 
                    ON amberGreenLeftBGTick=amberGreenRightBGTick
            )) ON blueBGTick=greenBGTick
    """,

    "shrines" : """
        SELECT COALESCE(sapphireShrineTick, amberShrineTick) as tick, sapphireLeftShrineHealth, sapphireRightShrineHealth, amberLeftShrineHealth, amberRightShrineHealth FROM
            (SELECT COALESCE(lsTick, rsTick) as sapphireShrineTick, leftShrineHealth as sapphireLeftShrineHealth, rightShrineHealth as sapphireRightShrineHealth FROM  
            (SELECT tick as lsTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as leftShrineHealth FROM CCitadel_Destroyable_Building WHERE (\"m_iTeamNum\" = 3 AND \"CBodyComponent__m_cellX\" < 63)) FULL OUTER JOIN
            (SELECT tick as rsTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as rightShrineHealth FROM CCitadel_Destroyable_Building WHERE (\"m_iTeamNum\" = 3 AND \"CBodyComponent__m_cellX\" > 63)) ON lsTick=rsTick) FULL OUTER JOIN

            (SELECT COALESCE(lsTick, rsTick) as amberShrineTick, leftShrineHealth as amberLeftShrineHealth, rightShrineHealth as amberRightShrineHealth FROM  
            (SELECT tick as lsTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as leftShrineHealth FROM CCitadel_Destroyable_Building WHERE (\"m_iTeamNum\" = 2 AND \"CBodyComponent__m_cellX\" < 63)) FULL OUTER JOIN
            (SELECT tick as rsTick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as rightShrineHealth FROM CCitadel_Destroyable_Building WHERE (\"m_iTeamNum\" = 2 AND \"CBodyComponent__m_cellX\" > 63)) ON lsTick=rsTick) ON sapphireShrineTick=amberShrineTick
    """,

    "midboss" : """
        SELECT CNPC_MidBoss.tick as tick, (CAST(\"m_iHealth\" AS DOUBLE) / CAST(\"m_iMaxHealth\" AS DOUBLE)) as midBossHealth, \"m_pGameRules__m_iAmberRejuvCount\" as AmberRejuvCount, \"m_pGameRules__m_iSapphireRejuvCount\" as SapphireRejuvCount, \"m_pGameRules__m_tAmberRejuvExpireTime\" as AmberRejuvExpireTime, \"m_pGameRules__m_tSapphireRejuvExpireTime\" as SapphireRejuvExpireTime, \"m_pGameRules__m_tNextMidBossSpawnTime\" as NextMidBossSpawnTime FROM (CNPC_MidBoss JOIN CCitadelGameRulesProxy ON CNPC_MidBoss.tick=CCitadelGameRulesProxy.tick)
    """,

    "rift" : """
        SELECT tick, \"m_pGameRules__m_nKothScoringTeam\" as RiftScoringTeam, \"m_pGameRules__m_timeKothScoring\" as timeRiftScored, \"m_pGameRules__m_timeKothCashInStarted\" as timeRiftStarted, \"m_pGameRules__m_timeKothGiveUp\" as timeRiftGiveUp, \"m_pGameRules__m_vKothCashInCurrentLocation\" as RiftCurrentLocation FROM CCitadelGameRulesProxy
    """,

    "troopers" : """ 
        SELECT ayTrooperTick as tick, amberYellowTrooperCount, amberBlueTrooperCount, amberGreenTrooperCount, sapphireYellowTrooperCount, sapphireBlueTrooperCount, sapphireGreenTrooperCount FROM 
        (
            (SELECT tick as ayTrooperTick, COUNT(*) as amberYellowTrooperCount FROM CNPC_Trooper WHERE (\"m_lifeState\" = 0 AND \"m_iHealth\" > 0 AND \"m_iTeamNum\" = 2 AND \"m_iLane\" = 1 AND (tick % tickMultiple) = 0) GROUP BY tick)
                FULL OUTER JOIN 
            (SELECT tick as abTrooperTick, COUNT(*) as amberBlueTrooperCount FROM CNPC_Trooper WHERE (\"m_lifeState\" = 0 AND \"m_iHealth\" > 0 AND \"m_iTeamNum\" = 2 AND \"m_iLane\" = 4 AND (tick % tickMultiple) = 0) GROUP BY tick)
                ON abTrooperTick=ayTrooperTick FULL OUTER JOIN
            (SELECT tick as agTrooperTick, COUNT(*) as amberGreenTrooperCount FROM CNPC_Trooper WHERE (\"m_lifeState\" = 0 AND \"m_iHealth\" > 0 AND \"m_iTeamNum\" = 2 AND \"m_iLane\" = 6 AND (tick % tickMultiple) = 0) GROUP BY tick)
                ON agTrooperTick=ayTrooperTick FULL OUTER JOIN
            (SELECT tick as syTrooperTick, COUNT(*) as sapphireYellowTrooperCount FROM CNPC_Trooper WHERE (\"m_lifeState\" = 0 AND \"m_iHealth\" > 0 AND \"m_iTeamNum\" = 3 AND \"m_iLane\" = 1 AND (tick % tickMultiple) = 0) GROUP BY tick)
                ON syTrooperTick=ayTrooperTick FULL OUTER JOIN 
            (SELECT tick as sbTrooperTick, COUNT(*) as sapphireBlueTrooperCount FROM CNPC_Trooper WHERE (\"m_lifeState\" = 0 AND \"m_iHealth\" > 0 AND \"m_iTeamNum\" = 3 AND \"m_iLane\" = 4 AND (tick % tickMultiple) = 0) GROUP BY tick)
                ON sbTrooperTick=ayTrooperTick FULL OUTER JOIN
            (SELECT tick as sgTrooperTick, COUNT(*) as sapphireGreenTrooperCount FROM CNPC_Trooper WHERE (\"m_lifeState\" = 0 AND \"m_iHealth\" > 0 AND \"m_iTeamNum\" = 3 AND \"m_iLane\" = 6 AND (tick % tickMultiple) = 0) GROUP BY tick)
                ON sgTrooperTick=ayTrooperTick
        )
    """,

    "amber_players" : """
        SELECT ap1Tick as tick,
        ap1Level, ap1Health, ap1Regen, ap1RespawnTime, ap1HeroID, ap1HeldSouls, ap1SoulNetWorth, ap1Kills, ap1Assists, ap1Deaths, ap1Alive, ap1XCell, ap1YCell, ap1ZCell, ap1XVec, ap1YVec, ap1ZVec, ap1LastRevealTime,
        ap2Level, ap2Health, ap2Regen, ap2RespawnTime, ap2HeroID, ap2HeldSouls, ap2SoulNetWorth, ap2Kills, ap2Assists, ap2Deaths, ap2Alive, ap2XCell, ap2YCell, ap2ZCell, ap2XVec, ap2YVec, ap2ZVec, ap2LastRevealTime,
        ap3Level, ap3Health, ap3Regen, ap3RespawnTime, ap3HeroID, ap3HeldSouls, ap3SoulNetWorth, ap3Kills, ap3Assists, ap3Deaths, ap3Alive, ap3XCell, ap3YCell, ap3ZCell, ap3XVec, ap3YVec, ap3ZVec, ap3LastRevealTime,
        ap4Level, ap4Health, ap4Regen, ap4RespawnTime, ap4HeroID, ap4HeldSouls, ap4SoulNetWorth, ap4Kills, ap4Assists, ap4Deaths, ap4Alive, ap4XCell, ap4YCell, ap4ZCell, ap4XVec, ap4YVec, ap4ZVec, ap4LastRevealTime,
        ap5Level, ap5Health, ap5Regen, ap5RespawnTime, ap5HeroID, ap5HeldSouls, ap5SoulNetWorth, ap5Kills, ap5Assists, ap5Deaths, ap5Alive, ap5XCell, ap5YCell, ap5ZCell, ap5XVec, ap5YVec, ap5ZVec, ap5LastRevealTime,
        ap6Level, ap6Health, ap6Regen, ap6RespawnTime, ap6HeroID, ap6HeldSouls, ap6SoulNetWorth, ap6Kills, ap6Assists, ap6Deaths, ap6Alive, ap6XCell, ap6YCell, ap6ZCell, ap6XVec, ap6YVec, ap6ZVec, ap6LastRevealTime
        FROM (
            (WITH pController AS (
                WITH target_index AS (
                    WITH teamData AS (
                        SELECT \"m_aPlayers\" FROM CCitadelTeam WHERE \"m_iTeamNum\" = 2 LIMIT 1) 
                    SELECT pIndex FROM (
                        SELECT (pIndices & 16383) AS pIndex, ROW_NUMBER() OVER () AS arrayIndex FROM (
                            SELECT UNNEST(teamData.\"m_aPlayers\") AS pIndices FROM teamData)) 
                    WHERE arrayIndex = 1) 
            SELECT tick AS pcTick, \"m_PlayerDataGlobal__m_iLevel\" AS ap1Level, (CAST(\"m_PlayerDataGlobal__m_iHealth\" AS DOUBLE) / CAST(\"m_PlayerDataGlobal__m_iHealthMax\" AS DOUBLE)) as ap1Health, \"m_PlayerDataGlobal__m_flHealthRegen\" as ap1Regen, \"m_PlayerDataGlobal__m_flRespawnTime\" as ap1RespawnTime, \"m_PlayerDataGlobal__m_nHeroID\" as ap1HeroID, \"m_PlayerDataGlobal__m_iGold\" as ap1HeldSouls, \"m_PlayerDataGlobal__m_iGoldNetWorth\" as ap1SoulNetWorth, \"m_PlayerDataGlobal__m_iPlayerKills\" as ap1Kills, \"m_PlayerDataGlobal__m_iPlayerAssists\" AS ap1Assists, \"m_PlayerDataGlobal__m_iDeaths\" as ap1Deaths, \"m_PlayerDataGlobal__m_bAlive\" as ap1Alive, (\"m_hPawn\" & 16383) as ap1PawnHandle 
                FROM CCitadelPlayerController WHERE (entity_index IN (SELECT pIndex FROM target_index)) AND ((tick % 3840) = 0)
            ),
                ppMinTickSelect AS (SELECT MIN(tick) as ppMinTick FROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT ap1PawnHandle FROM pController) AND ((tick % 3840) < 4)) GROUP BY (tick & -4))
            SELECT COALESCE(pcTick, ppTick) as ap1Tick, ap1Level, ap1Health, ap1Regen, ap1RespawnTime, ap1HeroID, ap1HeldSouls, ap1SoulNetWorth, ap1Kills, ap1Assists, ap1Deaths, ap1Alive, ap1XCell, ap1YCell, ap1ZCell, ap1XVec, ap1YVec, ap1ZVec, ap1LastRevealTime 
                FROM (
                    (SELECT (tick & -4) as ppTick, \"CBodyComponent__m_cellX\" as ap1XCell, \"CBodyComponent__m_cellY\" as ap1YCell, \"CBodyComponent__m_cellZ\" as ap1ZCell, \"CBodyComponent__m_vecX\" as ap1XVec, \"CBodyComponent__m_vecY\" as ap1YVec, \"CBodyComponent__m_vecZ\" as ap1ZVec, \"m_tLastRevealTime\" as ap1LastRevealTime 
                        FROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT ap1PawnHandle FROM pController) AND tick IN (SELECT ppMinTick FROM ppMinTickSelect))) RIGHT JOIN pController ON pcTick=ppTick
                )
            )
                FULL OUTER JOIN
            (WITH pController AS (WITH target_index AS (WITH teamData AS (SELECT \"m_aPlayers\" FROM CCitadelTeam WHERE \"m_iTeamNum\" = 2 LIMIT 1) SELECT pIndex FROM (SELECT (pIndices & 16383) AS pIndex, ROW_NUMBER() OVER () AS arrayIndex FROM (SELECT UNNEST(teamData.\"m_aPlayers\") AS pIndices FROM teamData)) WHERE arrayIndex = 2) SELECT tick AS pcTick, \"m_PlayerDataGlobal__m_iLevel\" AS ap2Level, (CAST(\"m_PlayerDataGlobal__m_iHealth\" AS DOUBLE) / CAST(\"m_PlayerDataGlobal__m_iHealthMax\" AS DOUBLE)) as ap2Health, \"m_PlayerDataGlobal__m_flHealthRegen\" as ap2Regen, \"m_PlayerDataGlobal__m_flRespawnTime\" as ap2RespawnTime, \"m_PlayerDataGlobal__m_nHeroID\" as ap2HeroID, \"m_PlayerDataGlobal__m_iGold\" as ap2HeldSouls, \"m_PlayerDataGlobal__m_iGoldNetWorth\" as ap2SoulNetWorth, \"m_PlayerDataGlobal__m_iPlayerKills\" as ap2Kills, \"m_PlayerDataGlobal__m_iPlayerAssists\" AS ap2Assists, \"m_PlayerDataGlobal__m_iDeaths\" as ap2Deaths, \"m_PlayerDataGlobal__m_bAlive\" as ap2Alive, (\"m_hPawn\" & 16383) as ap2PawnHandle FROM CCitadelPlayerController WHERE (entity_index IN (SELECT pIndex FROM target_index)) AND ((tick % 3840) = 0)),
                ppMinTickSelect AS (SELECT MIN(tick) as ppMinTick fROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT ap2PawnHandle FROM pController) AND ((tick % 3840) < 4)) GROUP BY (tick & -4))
            SELECT COALESCE(pcTick, ppTick) as ap2Tick, ap2Level, ap2Health, ap2Regen, ap2RespawnTime, ap2HeroID, ap2HeldSouls, ap2SoulNetWorth, ap2Kills, ap2Assists, ap2Deaths, ap2Alive, ap2XCell, ap2YCell, ap2ZCell, ap2XVec, ap2YVec, ap2ZVec, ap2LastRevealTime FROM 
            ((SELECT (tick & -4) as ppTick, \"CBodyComponent__m_cellX\" as ap2XCell, \"CBodyComponent__m_cellY\" as ap2YCell, \"CBodyComponent__m_cellZ\" as ap2ZCell, \"CBodyComponent__m_vecX\" as ap2XVec, \"CBodyComponent__m_vecY\" as ap2YVec, \"CBodyComponent__m_vecZ\" as ap2ZVec, \"m_tLastRevealTime\" as ap2LastRevealTime FROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT ap2PawnHandle FROM pController) AND tick IN (SELECT ppMinTick FROM ppMinTickSelect))) RIGHT JOIN pController ON pcTick=ppTick))
                ON ap2Tick=ap1Tick FULL OUTER JOIN
            (WITH pController AS (WITH target_index AS (WITH teamData AS (SELECT \"m_aPlayers\" FROM CCitadelTeam WHERE \"m_iTeamNum\" = 2 LIMIT 1) SELECT pIndex FROM (SELECT (pIndices & 16383) AS pIndex, ROW_NUMBER() OVER () AS arrayIndex FROM (SELECT UNNEST(teamData.\"m_aPlayers\") AS pIndices FROM teamData)) WHERE arrayIndex = 3) SELECT tick AS pcTick, \"m_PlayerDataGlobal__m_iLevel\" AS ap3Level, (CAST(\"m_PlayerDataGlobal__m_iHealth\" AS DOUBLE) / CAST(\"m_PlayerDataGlobal__m_iHealthMax\" AS DOUBLE)) as ap3Health, \"m_PlayerDataGlobal__m_flHealthRegen\" as ap3Regen, \"m_PlayerDataGlobal__m_flRespawnTime\" as ap3RespawnTime, \"m_PlayerDataGlobal__m_nHeroID\" as ap3HeroID, \"m_PlayerDataGlobal__m_iGold\" as ap3HeldSouls, \"m_PlayerDataGlobal__m_iGoldNetWorth\" as ap3SoulNetWorth, \"m_PlayerDataGlobal__m_iPlayerKills\" as ap3Kills, \"m_PlayerDataGlobal__m_iPlayerAssists\" AS ap3Assists, \"m_PlayerDataGlobal__m_iDeaths\" as ap3Deaths, \"m_PlayerDataGlobal__m_bAlive\" as ap3Alive, (\"m_hPawn\" & 16383) as ap3PawnHandle FROM CCitadelPlayerController WHERE (entity_index IN (SELECT pIndex FROM target_index)) AND ((tick % 3840) = 0)),
                ppMinTickSelect AS (SELECT MIN(tick) as ppMinTick fROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT ap3PawnHandle FROM pController) AND ((tick % 3840) < 4)) GROUP BY (tick & -4))
            SELECT COALESCE(pcTick, ppTick) as ap3Tick, ap3Level, ap3Health, ap3Regen, ap3RespawnTime, ap3HeroID, ap3HeldSouls, ap3SoulNetWorth, ap3Kills, ap3Assists, ap3Deaths, ap3Alive, ap3XCell, ap3YCell, ap3ZCell, ap3XVec, ap3YVec, ap3ZVec, ap3LastRevealTime FROM 
            ((SELECT (tick & -4) as ppTick, \"CBodyComponent__m_cellX\" as ap3XCell, \"CBodyComponent__m_cellY\" as ap3YCell, \"CBodyComponent__m_cellZ\" as ap3ZCell, \"CBodyComponent__m_vecX\" as ap3XVec, \"CBodyComponent__m_vecY\" as ap3YVec, \"CBodyComponent__m_vecZ\" as ap3ZVec, \"m_tLastRevealTime\" as ap3LastRevealTime FROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT ap3PawnHandle FROM pController) AND tick IN (SELECT ppMinTick FROM ppMinTickSelect))) RIGHT JOIN pController ON pcTick=ppTick))
                ON ap3Tick=ap1Tick FULL OUTER JOIN
            (WITH pController AS (WITH target_index AS (WITH teamData AS (SELECT \"m_aPlayers\" FROM CCitadelTeam WHERE \"m_iTeamNum\" = 2 LIMIT 1) SELECT pIndex FROM (SELECT (pIndices & 16383) AS pIndex, ROW_NUMBER() OVER () AS arrayIndex FROM (SELECT UNNEST(teamData.\"m_aPlayers\") AS pIndices FROM teamData)) WHERE arrayIndex = 4) SELECT tick AS pcTick, \"m_PlayerDataGlobal__m_iLevel\" AS ap4Level, (CAST(\"m_PlayerDataGlobal__m_iHealth\" AS DOUBLE) / CAST(\"m_PlayerDataGlobal__m_iHealthMax\" AS DOUBLE)) as ap4Health, \"m_PlayerDataGlobal__m_flHealthRegen\" as ap4Regen, \"m_PlayerDataGlobal__m_flRespawnTime\" as ap4RespawnTime, \"m_PlayerDataGlobal__m_nHeroID\" as ap4HeroID, \"m_PlayerDataGlobal__m_iGold\" as ap4HeldSouls, \"m_PlayerDataGlobal__m_iGoldNetWorth\" as ap4SoulNetWorth, \"m_PlayerDataGlobal__m_iPlayerKills\" as ap4Kills, \"m_PlayerDataGlobal__m_iPlayerAssists\" AS ap4Assists, \"m_PlayerDataGlobal__m_iDeaths\" as ap4Deaths, \"m_PlayerDataGlobal__m_bAlive\" as ap4Alive, (\"m_hPawn\" & 16383) as ap4PawnHandle FROM CCitadelPlayerController WHERE (entity_index IN (SELECT pIndex FROM target_index)) AND ((tick % 3840) = 0)),
                ppMinTickSelect AS (SELECT MIN(tick) as ppMinTick fROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT ap4PawnHandle FROM pController) AND ((tick % 3840) < 4)) GROUP BY (tick & -4))
            SELECT COALESCE(pcTick, ppTick) as ap4Tick, ap4Level, ap4Health, ap4Regen, ap4RespawnTime, ap4HeroID, ap4HeldSouls, ap4SoulNetWorth, ap4Kills, ap4Assists, ap4Deaths, ap4Alive, ap4XCell, ap4YCell, ap4ZCell, ap4XVec, ap4YVec, ap4ZVec, ap4LastRevealTime FROM 
            ((SELECT (tick & -4) as ppTick, \"CBodyComponent__m_cellX\" as ap4XCell, \"CBodyComponent__m_cellY\" as ap4YCell, \"CBodyComponent__m_cellZ\" as ap4ZCell, \"CBodyComponent__m_vecX\" as ap4XVec, \"CBodyComponent__m_vecY\" as ap4YVec, \"CBodyComponent__m_vecZ\" as ap4ZVec, \"m_tLastRevealTime\" as ap4LastRevealTime FROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT ap4PawnHandle FROM pController) AND tick IN (SELECT ppMinTick FROM ppMinTickSelect))) RIGHT JOIN pController ON pcTick=ppTick))
                ON ap4Tick=ap1Tick FULL OUTER JOIN
            (WITH pController AS (WITH target_index AS (WITH teamData AS (SELECT \"m_aPlayers\" FROM CCitadelTeam WHERE \"m_iTeamNum\" = 2 LIMIT 1) SELECT pIndex FROM (SELECT (pIndices & 16383) AS pIndex, ROW_NUMBER() OVER () AS arrayIndex FROM (SELECT UNNEST(teamData.\"m_aPlayers\") AS pIndices FROM teamData)) WHERE arrayIndex = 5) SELECT tick AS pcTick, \"m_PlayerDataGlobal__m_iLevel\" AS ap5Level, (CAST(\"m_PlayerDataGlobal__m_iHealth\" AS DOUBLE) / CAST(\"m_PlayerDataGlobal__m_iHealthMax\" AS DOUBLE)) as ap5Health, \"m_PlayerDataGlobal__m_flHealthRegen\" as ap5Regen, \"m_PlayerDataGlobal__m_flRespawnTime\" as ap5RespawnTime, \"m_PlayerDataGlobal__m_nHeroID\" as ap5HeroID, \"m_PlayerDataGlobal__m_iGold\" as ap5HeldSouls, \"m_PlayerDataGlobal__m_iGoldNetWorth\" as ap5SoulNetWorth, \"m_PlayerDataGlobal__m_iPlayerKills\" as ap5Kills, \"m_PlayerDataGlobal__m_iPlayerAssists\" AS ap5Assists, \"m_PlayerDataGlobal__m_iDeaths\" as ap5Deaths, \"m_PlayerDataGlobal__m_bAlive\" as ap5Alive, (\"m_hPawn\" & 16383) as ap5PawnHandle FROM CCitadelPlayerController WHERE (entity_index IN (SELECT pIndex FROM target_index)) AND ((tick % 3840) = 0)),
                ppMinTickSelect AS (SELECT MIN(tick) as ppMinTick fROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT ap5PawnHandle FROM pController) AND ((tick % 3840) < 4)) GROUP BY (tick & -4))
            SELECT COALESCE(pcTick, ppTick) as ap5Tick, ap5Level, ap5Health, ap5Regen, ap5RespawnTime, ap5HeroID, ap5HeldSouls, ap5SoulNetWorth, ap5Kills, ap5Assists, ap5Deaths, ap5Alive, ap5XCell, ap5YCell, ap5ZCell, ap5XVec, ap5YVec, ap5ZVec, ap5LastRevealTime FROM 
            ((SELECT (tick & -4) as ppTick, \"CBodyComponent__m_cellX\" as ap5XCell, \"CBodyComponent__m_cellY\" as ap5YCell, \"CBodyComponent__m_cellZ\" as ap5ZCell, \"CBodyComponent__m_vecX\" as ap5XVec, \"CBodyComponent__m_vecY\" as ap5YVec, \"CBodyComponent__m_vecZ\" as ap5ZVec, \"m_tLastRevealTime\" as ap5LastRevealTime FROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT ap5PawnHandle FROM pController) AND tick IN (SELECT ppMinTick FROM ppMinTickSelect))) RIGHT JOIN pController ON pcTick=ppTick))
                ON ap5Tick=ap1Tick FULL OUTER JOIN
            (WITH pController AS (WITH target_index AS (WITH teamData AS (SELECT \"m_aPlayers\" FROM CCitadelTeam WHERE \"m_iTeamNum\" = 2 LIMIT 1) SELECT pIndex FROM (SELECT (pIndices & 16383) AS pIndex, ROW_NUMBER() OVER () AS arrayIndex FROM (SELECT UNNEST(teamData.\"m_aPlayers\") AS pIndices FROM teamData)) WHERE arrayIndex = 6) SELECT tick AS pcTick, \"m_PlayerDataGlobal__m_iLevel\" AS ap6Level, (CAST(\"m_PlayerDataGlobal__m_iHealth\" AS DOUBLE) / CAST(\"m_PlayerDataGlobal__m_iHealthMax\" AS DOUBLE)) as ap6Health, \"m_PlayerDataGlobal__m_flHealthRegen\" as ap6Regen, \"m_PlayerDataGlobal__m_flRespawnTime\" as ap6RespawnTime, \"m_PlayerDataGlobal__m_nHeroID\" as ap6HeroID, \"m_PlayerDataGlobal__m_iGold\" as ap6HeldSouls, \"m_PlayerDataGlobal__m_iGoldNetWorth\" as ap6SoulNetWorth, \"m_PlayerDataGlobal__m_iPlayerKills\" as ap6Kills, \"m_PlayerDataGlobal__m_iPlayerAssists\" AS ap6Assists, \"m_PlayerDataGlobal__m_iDeaths\" as ap6Deaths, \"m_PlayerDataGlobal__m_bAlive\" as ap6Alive, (\"m_hPawn\" & 16383) as ap6PawnHandle FROM CCitadelPlayerController WHERE (entity_index IN (SELECT pIndex FROM target_index)) AND ((tick % 3840) = 0)),
                ppMinTickSelect AS (SELECT MIN(tick) as ppMinTick fROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT ap6PawnHandle FROM pController) AND ((tick % 3840) < 4)) GROUP BY (tick & -4))
            SELECT COALESCE(pcTick, ppTick) as ap6Tick, ap6Level, ap6Health, ap6Regen, ap6RespawnTime, ap6HeroID, ap6HeldSouls, ap6SoulNetWorth, ap6Kills, ap6Assists, ap6Deaths, ap6Alive, ap6XCell, ap6YCell, ap6ZCell, ap6XVec, ap6YVec, ap6ZVec, ap6LastRevealTime FROM 
            ((SELECT (tick & -4) as ppTick, \"CBodyComponent__m_cellX\" as ap6XCell, \"CBodyComponent__m_cellY\" as ap6YCell, \"CBodyComponent__m_cellZ\" as ap6ZCell, \"CBodyComponent__m_vecX\" as ap6XVec, \"CBodyComponent__m_vecY\" as ap6YVec, \"CBodyComponent__m_vecZ\" as ap6ZVec, \"m_tLastRevealTime\" as ap6LastRevealTime FROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT ap6PawnHandle FROM pController) AND tick IN (SELECT ppMinTick FROM ppMinTickSelect))) RIGHT JOIN pController ON pcTick=ppTick))
                ON ap6Tick=ap1Tick
        )
    """,

    "sapphire_players" : """
        SELECT sp1Tick as tick,
        sp1Level, sp1Health, sp1Regen, sp1RespawnTime, sp1HeroID, sp1HeldSouls, sp1SoulNetWorth, sp1Kills, sp1Assists, sp1Deaths, sp1Alive, sp1XCell, sp1YCell, sp1ZCell, sp1XVec, sp1YVec, sp1ZVec, sp1LastRevealTime,
        sp2Level, sp2Health, sp2Regen, sp2RespawnTime, sp2HeroID, sp2HeldSouls, sp2SoulNetWorth, sp2Kills, sp2Assists, sp2Deaths, sp2Alive, sp2XCell, sp2YCell, sp2ZCell, sp2XVec, sp2YVec, sp2ZVec, sp2LastRevealTime,
        sp3Level, sp3Health, sp3Regen, sp3RespawnTime, sp3HeroID, sp3HeldSouls, sp3SoulNetWorth, sp3Kills, sp3Assists, sp3Deaths, sp3Alive, sp3XCell, sp3YCell, sp3ZCell, sp3XVec, sp3YVec, sp3ZVec, sp3LastRevealTime,
        sp4Level, sp4Health, sp4Regen, sp4RespawnTime, sp4HeroID, sp4HeldSouls, sp4SoulNetWorth, sp4Kills, sp4Assists, sp4Deaths, sp4Alive, sp4XCell, sp4YCell, sp4ZCell, sp4XVec, sp4YVec, sp4ZVec, sp4LastRevealTime,
        sp5Level, sp5Health, sp5Regen, sp5RespawnTime, sp5HeroID, sp5HeldSouls, sp5SoulNetWorth, sp5Kills, sp5Assists, sp5Deaths, sp5Alive, sp5XCell, sp5YCell, sp5ZCell, sp5XVec, sp5YVec, sp5ZVec, sp5LastRevealTime,
        sp6Level, sp6Health, sp6Regen, sp6RespawnTime, sp6HeroID, sp6HeldSouls, sp6SoulNetWorth, sp6Kills, sp6Assists, sp6Deaths, sp6Alive, sp6XCell, sp6YCell, sp6ZCell, sp6XVec, sp6YVec, sp6ZVec, sp6LastRevealTime
        FROM (
            (WITH pController AS (WITH target_index AS (WITH teamData AS (SELECT \"m_aPlayers\" FROM CCitadelTeam WHERE \"m_iTeamNum\" = 3 LIMIT 1) SELECT pIndex FROM (SELECT (pIndices & 16383) AS pIndex, ROW_NUMBER() OVER () AS arrayIndex FROM (SELECT UNNEST(teamData.\"m_aPlayers\") AS pIndices FROM teamData)) WHERE arrayIndex = 1) SELECT tick AS pcTick, \"m_PlayerDataGlobal__m_iLevel\" AS sp1Level, (CAST(\"m_PlayerDataGlobal__m_iHealth\" AS DOUBLE) / CAST(\"m_PlayerDataGlobal__m_iHealthMax\" AS DOUBLE)) as sp1Health, \"m_PlayerDataGlobal__m_flHealthRegen\" as sp1Regen, \"m_PlayerDataGlobal__m_flRespawnTime\" as sp1RespawnTime, \"m_PlayerDataGlobal__m_nHeroID\" as sp1HeroID, \"m_PlayerDataGlobal__m_iGold\" as sp1HeldSouls, \"m_PlayerDataGlobal__m_iGoldNetWorth\" as sp1SoulNetWorth, \"m_PlayerDataGlobal__m_iPlayerKills\" as sp1Kills, \"m_PlayerDataGlobal__m_iPlayerAssists\" AS sp1Assists, \"m_PlayerDataGlobal__m_iDeaths\" as sp1Deaths, \"m_PlayerDataGlobal__m_bAlive\" as sp1Alive, (\"m_hPawn\" & 16383) as sp1PawnHandle FROM CCitadelPlayerController WHERE (entity_index IN (SELECT pIndex FROM target_index)) AND ((tick % 3840) = 0)),
                ppMinTickSelect AS (SELECT MIN(tick) as ppMinTick fROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT sp1PawnHandle FROM pController) AND ((tick % 3840) < 4)) GROUP BY (tick & -4))
            SELECT COALESCE(pcTick, ppTick) as sp1Tick, sp1Level, sp1Health, sp1Regen, sp1RespawnTime, sp1HeroID, sp1HeldSouls, sp1SoulNetWorth, sp1Kills, sp1Assists, sp1Deaths, sp1Alive, sp1XCell, sp1YCell, sp1ZCell, sp1XVec, sp1YVec, sp1ZVec, sp1LastRevealTime FROM 
            ((SELECT (tick & -4) as ppTick, \"CBodyComponent__m_cellX\" as sp1XCell, \"CBodyComponent__m_cellY\" as sp1YCell, \"CBodyComponent__m_cellZ\" as sp1ZCell, \"CBodyComponent__m_vecX\" as sp1XVec, \"CBodyComponent__m_vecY\" as sp1YVec, \"CBodyComponent__m_vecZ\" as sp1ZVec, \"m_tLastRevealTime\" as sp1LastRevealTime FROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT sp1PawnHandle FROM pController) AND tick IN (SELECT ppMinTick FROM ppMinTickSelect))) RIGHT JOIN pController ON pcTick=ppTick))
                FULL OUTER JOIN
            (WITH pController AS (WITH target_index AS (WITH teamData AS (SELECT \"m_aPlayers\" FROM CCitadelTeam WHERE \"m_iTeamNum\" = 3 LIMIT 1) SELECT pIndex FROM (SELECT (pIndices & 16383) AS pIndex, ROW_NUMBER() OVER () AS arrayIndex FROM (SELECT UNNEST(teamData.\"m_aPlayers\") AS pIndices FROM teamData)) WHERE arrayIndex = 2) SELECT tick AS pcTick, \"m_PlayerDataGlobal__m_iLevel\" AS sp2Level, (CAST(\"m_PlayerDataGlobal__m_iHealth\" AS DOUBLE) / CAST(\"m_PlayerDataGlobal__m_iHealthMax\" AS DOUBLE)) as sp2Health, \"m_PlayerDataGlobal__m_flHealthRegen\" as sp2Regen, \"m_PlayerDataGlobal__m_flRespawnTime\" as sp2RespawnTime, \"m_PlayerDataGlobal__m_nHeroID\" as sp2HeroID, \"m_PlayerDataGlobal__m_iGold\" as sp2HeldSouls, \"m_PlayerDataGlobal__m_iGoldNetWorth\" as sp2SoulNetWorth, \"m_PlayerDataGlobal__m_iPlayerKills\" as sp2Kills, \"m_PlayerDataGlobal__m_iPlayerAssists\" AS sp2Assists, \"m_PlayerDataGlobal__m_iDeaths\" as sp2Deaths, \"m_PlayerDataGlobal__m_bAlive\" as sp2Alive, (\"m_hPawn\" & 16383) as sp2PawnHandle FROM CCitadelPlayerController WHERE (entity_index IN (SELECT pIndex FROM target_index)) AND ((tick % 3840) = 0)),
                ppMinTickSelect AS (SELECT MIN(tick) as ppMinTick fROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT sp2PawnHandle FROM pController) AND ((tick % 3840) < 4)) GROUP BY (tick & -4))
            SELECT COALESCE(pcTick, ppTick) as sp2Tick, sp2Level, sp2Health, sp2Regen, sp2RespawnTime, sp2HeroID, sp2HeldSouls, sp2SoulNetWorth, sp2Kills, sp2Assists, sp2Deaths, sp2Alive, sp2XCell, sp2YCell, sp2ZCell, sp2XVec, sp2YVec, sp2ZVec, sp2LastRevealTime FROM 
            ((SELECT (tick & -4) as ppTick, \"CBodyComponent__m_cellX\" as sp2XCell, \"CBodyComponent__m_cellY\" as sp2YCell, \"CBodyComponent__m_cellZ\" as sp2ZCell, \"CBodyComponent__m_vecX\" as sp2XVec, \"CBodyComponent__m_vecY\" as sp2YVec, \"CBodyComponent__m_vecZ\" as sp2ZVec, \"m_tLastRevealTime\" as sp2LastRevealTime FROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT sp2PawnHandle FROM pController) AND tick IN (SELECT ppMinTick FROM ppMinTickSelect))) RIGHT JOIN pController ON pcTick=ppTick))
                ON sp2Tick=sp1Tick FULL OUTER JOIN
            (WITH pController AS (WITH target_index AS (WITH teamData AS (SELECT \"m_aPlayers\" FROM CCitadelTeam WHERE \"m_iTeamNum\" = 3 LIMIT 1) SELECT pIndex FROM (SELECT (pIndices & 16383) AS pIndex, ROW_NUMBER() OVER () AS arrayIndex FROM (SELECT UNNEST(teamData.\"m_aPlayers\") AS pIndices FROM teamData)) WHERE arrayIndex = 3) SELECT tick AS pcTick, \"m_PlayerDataGlobal__m_iLevel\" AS sp3Level, (CAST(\"m_PlayerDataGlobal__m_iHealth\" AS DOUBLE) / CAST(\"m_PlayerDataGlobal__m_iHealthMax\" AS DOUBLE)) as sp3Health, \"m_PlayerDataGlobal__m_flHealthRegen\" as sp3Regen, \"m_PlayerDataGlobal__m_flRespawnTime\" as sp3RespawnTime, \"m_PlayerDataGlobal__m_nHeroID\" as sp3HeroID, \"m_PlayerDataGlobal__m_iGold\" as sp3HeldSouls, \"m_PlayerDataGlobal__m_iGoldNetWorth\" as sp3SoulNetWorth, \"m_PlayerDataGlobal__m_iPlayerKills\" as sp3Kills, \"m_PlayerDataGlobal__m_iPlayerAssists\" AS sp3Assists, \"m_PlayerDataGlobal__m_iDeaths\" as sp3Deaths, \"m_PlayerDataGlobal__m_bAlive\" as sp3Alive, (\"m_hPawn\" & 16383) as sp3PawnHandle FROM CCitadelPlayerController WHERE (entity_index IN (SELECT pIndex FROM target_index)) AND ((tick % 3840) = 0)),
                ppMinTickSelect AS (SELECT MIN(tick) as ppMinTick fROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT sp3PawnHandle FROM pController) AND ((tick % 3840) < 4)) GROUP BY (tick & -4))
            SELECT COALESCE(pcTick, ppTick) as sp3Tick, sp3Level, sp3Health, sp3Regen, sp3RespawnTime, sp3HeroID, sp3HeldSouls, sp3SoulNetWorth, sp3Kills, sp3Assists, sp3Deaths, sp3Alive, sp3XCell, sp3YCell, sp3ZCell, sp3XVec, sp3YVec, sp3ZVec, sp3LastRevealTime FROM 
            ((SELECT (tick & -4) as ppTick, \"CBodyComponent__m_cellX\" as sp3XCell, \"CBodyComponent__m_cellY\" as sp3YCell, \"CBodyComponent__m_cellZ\" as sp3ZCell, \"CBodyComponent__m_vecX\" as sp3XVec, \"CBodyComponent__m_vecY\" as sp3YVec, \"CBodyComponent__m_vecZ\" as sp3ZVec, \"m_tLastRevealTime\" as sp3LastRevealTime FROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT sp3PawnHandle FROM pController) AND tick IN (SELECT ppMinTick FROM ppMinTickSelect))) RIGHT JOIN pController ON pcTick=ppTick))
                ON sp3Tick=sp1Tick FULL OUTER JOIN
            (WITH pController AS (WITH target_index AS (WITH teamData AS (SELECT \"m_aPlayers\" FROM CCitadelTeam WHERE \"m_iTeamNum\" = 3 LIMIT 1) SELECT pIndex FROM (SELECT (pIndices & 16383) AS pIndex, ROW_NUMBER() OVER () AS arrayIndex FROM (SELECT UNNEST(teamData.\"m_aPlayers\") AS pIndices FROM teamData)) WHERE arrayIndex = 4) SELECT tick AS pcTick, \"m_PlayerDataGlobal__m_iLevel\" AS sp4Level, (CAST(\"m_PlayerDataGlobal__m_iHealth\" AS DOUBLE) / CAST(\"m_PlayerDataGlobal__m_iHealthMax\" AS DOUBLE)) as sp4Health, \"m_PlayerDataGlobal__m_flHealthRegen\" as sp4Regen, \"m_PlayerDataGlobal__m_flRespawnTime\" as sp4RespawnTime, \"m_PlayerDataGlobal__m_nHeroID\" as sp4HeroID, \"m_PlayerDataGlobal__m_iGold\" as sp4HeldSouls, \"m_PlayerDataGlobal__m_iGoldNetWorth\" as sp4SoulNetWorth, \"m_PlayerDataGlobal__m_iPlayerKills\" as sp4Kills, \"m_PlayerDataGlobal__m_iPlayerAssists\" AS sp4Assists, \"m_PlayerDataGlobal__m_iDeaths\" as sp4Deaths, \"m_PlayerDataGlobal__m_bAlive\" as sp4Alive, (\"m_hPawn\" & 16383) as sp4PawnHandle FROM CCitadelPlayerController WHERE (entity_index IN (SELECT pIndex FROM target_index)) AND ((tick % 3840) = 0)),
                ppMinTickSelect AS (SELECT MIN(tick) as ppMinTick fROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT sp4PawnHandle FROM pController) AND ((tick % 3840) < 4)) GROUP BY (tick & -4))
            SELECT COALESCE(pcTick, ppTick) as sp4Tick, sp4Level, sp4Health, sp4Regen, sp4RespawnTime, sp4HeroID, sp4HeldSouls, sp4SoulNetWorth, sp4Kills, sp4Assists, sp4Deaths, sp4Alive, sp4XCell, sp4YCell, sp4ZCell, sp4XVec, sp4YVec, sp4ZVec, sp4LastRevealTime FROM 
            ((SELECT (tick & -4) as ppTick, \"CBodyComponent__m_cellX\" as sp4XCell, \"CBodyComponent__m_cellY\" as sp4YCell, \"CBodyComponent__m_cellZ\" as sp4ZCell, \"CBodyComponent__m_vecX\" as sp4XVec, \"CBodyComponent__m_vecY\" as sp4YVec, \"CBodyComponent__m_vecZ\" as sp4ZVec, \"m_tLastRevealTime\" as sp4LastRevealTime FROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT sp4PawnHandle FROM pController) AND tick IN (SELECT ppMinTick FROM ppMinTickSelect))) RIGHT JOIN pController ON pcTick=ppTick))
                ON sp4Tick=sp1Tick FULL OUTER JOIN
            (WITH pController AS (WITH target_index AS (WITH teamData AS (SELECT \"m_aPlayers\" FROM CCitadelTeam WHERE \"m_iTeamNum\" = 3 LIMIT 1) SELECT pIndex FROM (SELECT (pIndices & 16383) AS pIndex, ROW_NUMBER() OVER () AS arrayIndex FROM (SELECT UNNEST(teamData.\"m_aPlayers\") AS pIndices FROM teamData)) WHERE arrayIndex = 5) SELECT tick AS pcTick, \"m_PlayerDataGlobal__m_iLevel\" AS sp5Level, (CAST(\"m_PlayerDataGlobal__m_iHealth\" AS DOUBLE) / CAST(\"m_PlayerDataGlobal__m_iHealthMax\" AS DOUBLE)) as sp5Health, \"m_PlayerDataGlobal__m_flHealthRegen\" as sp5Regen, \"m_PlayerDataGlobal__m_flRespawnTime\" as sp5RespawnTime, \"m_PlayerDataGlobal__m_nHeroID\" as sp5HeroID, \"m_PlayerDataGlobal__m_iGold\" as sp5HeldSouls, \"m_PlayerDataGlobal__m_iGoldNetWorth\" as sp5SoulNetWorth, \"m_PlayerDataGlobal__m_iPlayerKills\" as sp5Kills, \"m_PlayerDataGlobal__m_iPlayerAssists\" AS sp5Assists, \"m_PlayerDataGlobal__m_iDeaths\" as sp5Deaths, \"m_PlayerDataGlobal__m_bAlive\" as sp5Alive, (\"m_hPawn\" & 16383) as sp5PawnHandle FROM CCitadelPlayerController WHERE (entity_index IN (SELECT pIndex FROM target_index)) AND ((tick % 3840) = 0)),
                ppMinTickSelect AS (SELECT MIN(tick) as ppMinTick fROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT sp5PawnHandle FROM pController) AND ((tick % 3840) < 4)) GROUP BY (tick & -4))
            SELECT COALESCE(pcTick, ppTick) as sp5Tick, sp5Level, sp5Health, sp5Regen, sp5RespawnTime, sp5HeroID, sp5HeldSouls, sp5SoulNetWorth, sp5Kills, sp5Assists, sp5Deaths, sp5Alive, sp5XCell, sp5YCell, sp5ZCell, sp5XVec, sp5YVec, sp5ZVec, sp5LastRevealTime FROM 
            ((SELECT (tick & -4) as ppTick, \"CBodyComponent__m_cellX\" as sp5XCell, \"CBodyComponent__m_cellY\" as sp5YCell, \"CBodyComponent__m_cellZ\" as sp5ZCell, \"CBodyComponent__m_vecX\" as sp5XVec, \"CBodyComponent__m_vecY\" as sp5YVec, \"CBodyComponent__m_vecZ\" as sp5ZVec, \"m_tLastRevealTime\" as sp5LastRevealTime FROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT sp5PawnHandle FROM pController) AND tick IN (SELECT ppMinTick FROM ppMinTickSelect))) RIGHT JOIN pController ON pcTick=ppTick))
                ON sp5Tick=sp1Tick FULL OUTER JOIN
            (WITH pController AS (WITH target_index AS (WITH teamData AS (SELECT \"m_aPlayers\" FROM CCitadelTeam WHERE \"m_iTeamNum\" = 3 LIMIT 1) SELECT pIndex FROM (SELECT (pIndices & 16383) AS pIndex, ROW_NUMBER() OVER () AS arrayIndex FROM (SELECT UNNEST(teamData.\"m_aPlayers\") AS pIndices FROM teamData)) WHERE arrayIndex = 6) SELECT tick AS pcTick, \"m_PlayerDataGlobal__m_iLevel\" AS sp6Level, (CAST(\"m_PlayerDataGlobal__m_iHealth\" AS DOUBLE) / CAST(\"m_PlayerDataGlobal__m_iHealthMax\" AS DOUBLE)) as sp6Health, \"m_PlayerDataGlobal__m_flHealthRegen\" as sp6Regen, \"m_PlayerDataGlobal__m_flRespawnTime\" as sp6RespawnTime, \"m_PlayerDataGlobal__m_nHeroID\" as sp6HeroID, \"m_PlayerDataGlobal__m_iGold\" as sp6HeldSouls, \"m_PlayerDataGlobal__m_iGoldNetWorth\" as sp6SoulNetWorth, \"m_PlayerDataGlobal__m_iPlayerKills\" as sp6Kills, \"m_PlayerDataGlobal__m_iPlayerAssists\" AS sp6Assists, \"m_PlayerDataGlobal__m_iDeaths\" as sp6Deaths, \"m_PlayerDataGlobal__m_bAlive\" as sp6Alive, (\"m_hPawn\" & 16383) as sp6PawnHandle FROM CCitadelPlayerController WHERE (entity_index IN (SELECT pIndex FROM target_index)) AND ((tick % 3840) = 0)),
                ppMinTickSelect AS (SELECT MIN(tick) as ppMinTick fROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT sp6PawnHandle FROM pController) AND ((tick % 3840) < 4)) GROUP BY (tick & -4))
            SELECT COALESCE(pcTick, ppTick) as sp6Tick, sp6Level, sp6Health, sp6Regen, sp6RespawnTime, sp6HeroID, sp6HeldSouls, sp6SoulNetWorth, sp6Kills, sp6Assists, sp6Deaths, sp6Alive, sp6XCell, sp6YCell, sp6ZCell, sp6XVec, sp6YVec, sp6ZVec, sp6LastRevealTime FROM 
            ((SELECT (tick & -4) as ppTick, \"CBodyComponent__m_cellX\" as sp6XCell, \"CBodyComponent__m_cellY\" as sp6YCell, \"CBodyComponent__m_cellZ\" as sp6ZCell, \"CBodyComponent__m_vecX\" as sp6XVec, \"CBodyComponent__m_vecY\" as sp6YVec, \"CBodyComponent__m_vecZ\" as sp6ZVec, \"m_tLastRevealTime\" as sp6LastRevealTime FROM CCitadelPlayerPawn WHERE (entity_index IN (SELECT sp6PawnHandle FROM pController) AND tick IN (SELECT ppMinTick FROM ppMinTickSelect))) RIGHT JOIN pController ON pcTick=ppTick))
                ON sp6Tick=sp1Tick
        )
    """
}

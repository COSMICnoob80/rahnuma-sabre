import React, { useState, useCallback } from 'react';
import {
  View, Text, StyleSheet, ScrollView, TouchableOpacity, RefreshControl
} from 'react-native';
import { useFocusEffect, useNavigation } from '@react-navigation/native';
import { getHoldings, getTotalIncomeByMonth, getExpenseTotalByMonth, getSetting, getAssets } from '../database/db';
import { Holding } from '../types';
import type { AssetRecord } from '../database/db';
import { calculateFIRE, formatPKR } from '../utils/calculators';
import { colors } from '../theme/colors';
import { spacing, radius } from '../theme/spacing';
import { typography } from '../theme/typography';
import { Card, Button, LoadingState } from '../components';
import { fonts } from '../utils/fonts';

export default function DashboardScreen() {
  const navigation = useNavigation<any>();
  const [holdings, setHoldings] = useState<Holding[]>([]);
  const [totalIncome, setTotalIncome] = useState(0);
  const [monthlyExpenses, setMonthlyExpenses] = useState(0);
  const [fireTarget, setFireTarget] = useState(0);
  const [refreshing, setRefreshing] = useState(false);
  const [loading, setLoading] = useState(true);
  const [cash, setCash] = useState(0);
  const [property, setProperty] = useState(0);
  const [assets, setAssets] = useState<AssetRecord[]>([]);

  const now = new Date();
  const month = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}`;

  const load = useCallback(async () => {
    const h = await getHoldings();
    setHoldings(h);
    // Income and expenses must cover the same month, or the savings rate and
    // the FIRE contribution are both wrong.
    const inc = await getTotalIncomeByMonth(month);
    setTotalIncome(inc);
    const exp = await getExpenseTotalByMonth(month);
    setMonthlyExpenses(exp);
    const ft = await getSetting('fire_target');
    setFireTarget(ft ? parseFloat(ft) : 0);
    const c = await getSetting('cash');
    setCash(c ? parseFloat(c) : 0);
    const p = await getSetting('property');
    setProperty(p ? parseFloat(p) : 0);
    // Imported non-cash rows (gold, property, funds) live in their own table;
    // without this read the import confirmation was true of no screen.
    const a = await getAssets();
    setAssets(a);
    setLoading(false);
  }, [month]);

  useFocusEffect(useCallback(() => { load(); }, [load]));

  const onRefresh = async () => {
    setRefreshing(true);
    await load();
    setRefreshing(false);
  };

  const portfolioValue = holdings.reduce((sum, h) => sum + (h.current_price ?? h.avg_buy_price) * h.quantity, 0);
  const portfolioCost = holdings.reduce((sum, h) => sum + h.avg_buy_price * h.quantity, 0);
  const portfolioGain = portfolioValue - portfolioCost;
  const portfolioGainPct = portfolioCost > 0 ? (portfolioGain / portfolioCost) * 100 : 0;

  // Facts that exist in this schema: largest holding, top-five share, and the
  // unrealized portfolio-vs-cost figure. All computed locally from the ledger.
  const holdingValue = (h: Holding) => (h.current_price ?? h.avg_buy_price) * h.quantity;
  const largestHolding = holdings.reduce<Holding | null>((best, h) => {
    if (!best) return h;
    return holdingValue(h) > holdingValue(best) ? h : best;
  }, null);
  const largestPct = portfolioValue > 0 && largestHolding
    ? (holdingValue(largestHolding) / portfolioValue) * 100
    : 0;
  const topFivePct = portfolioValue > 0
    ? (holdings
        .map(holdingValue)
        .sort((a, b) => b - a)
        .slice(0, 5)
        .reduce((sum, v) => sum + v, 0) /
        portfolioValue) *
      100
    : 0;
  const importedAssetsValue = assets.reduce((sum, a) => sum + (a.amount_pkr || 0), 0);
  // First-run means no ledger of any kind yet: no holdings and no imported rows.
  const isFirstRun = holdings.length === 0 && assets.length === 0;
  const netWorth = portfolioValue + cash + property + importedAssetsValue;
  const savingsRate = totalIncome > 0 ? ((totalIncome - monthlyExpenses) / totalIncome) * 100 : 0;
  const currentSavings = totalIncome - monthlyExpenses;

  // Corpus counts everything the user actually owns, so FIRE progress reflects
  // real net worth instead of a value that was never populated.
  const currentCorpus = netWorth;
  // No expense data means no target: passing a placeholder here used to produce
  // a Rs 300 "FIRE Achieved!" verdict for a brand-new user.
  const autoFire = calculateFIRE(monthlyExpenses, currentCorpus, Math.max(currentSavings, 0), 10);
  // One target wins. A target saved in Settings drives the whole card —
  // corpus, percentage and verdict — and only when none is saved does the
  // auto-calculated target apply. Mixing the two let the card print
  // "66.7% of target" beside "FIRE Achieved!".
  const fire = fireTarget > 0
    ? calculateFIRE(monthlyExpenses, currentCorpus, Math.max(currentSavings, 0), 10, 0, 4, fireTarget)
    : autoFire;
  const effectiveFireTarget = fireTarget > 0 ? fireTarget : autoFire.targetCorpus;
  // A target exists two ways: an explicit save in Settings, or auto-calculated
  // from monthly expenses. Honouring only the second hid a number the user
  // entered themselves, so either source is enough to show real math.
  const hasFireMath = fire.hasExpenseData || fireTarget > 0;
  const fireProgressPct = hasFireMath && effectiveFireTarget > 0
    ? Math.min((currentCorpus / effectiveFireTarget) * 100, 100)
    : 0;

  if (loading) {
    return (
      <View style={styles.container}>
        <LoadingState label="Loading dashboard..." />
      </View>
    );
  }

  return (
    <ScrollView
      style={styles.container}
      refreshControl={<RefreshControl refreshing={refreshing} onRefresh={onRefresh} tintColor={colors.accent} />}
    >
      <Text style={styles.date}>{now.toLocaleDateString('en-PK', { weekday: 'long', month: 'long', day: 'numeric' })}</Text>

      <View style={styles.entryRow}>
        <Button
          label="Morning briefing"
          onPress={() => navigation.navigate('Briefing')}
          variant="secondary"
          style={styles.entryBtn}
        />
        <Button
          label="Market outlook"
          onPress={() => navigation.navigate('Outlook')}
          variant="secondary"
          style={[styles.entryBtn, styles.entryBtnSpaced]}
        />
      </View>

      {holdings.length > 0 && (
        <TouchableOpacity activeOpacity={0.8} onPress={() => navigation.navigate('Briefing')}>
          <Card>
            <Text style={typography.sectionTitle}>Today's facts</Text>
            {largestHolding && (
              <Text style={typography.bodyStrong}>
                {largestHolding.ticker} · {largestPct.toFixed(1)}% of portfolio
              </Text>
            )}
            <Text style={typography.body}>Top five · {topFivePct.toFixed(1)}% of portfolio</Text>
            <Text style={[typography.bodyStrong, { color: portfolioGain >= 0 ? colors.success : colors.danger }]}>
              {portfolioGain >= 0 ? '+' : ''}{formatPKR(portfolioGain)} unrealized, from your ledger
            </Text>
            <Text style={typography.caption}>
              From your ledger · {now.toLocaleDateString('en-PK', { year: 'numeric', month: 'short', day: 'numeric' })}
            </Text>
          </Card>
        </TouchableOpacity>
      )}

      {isFirstRun && (
        <Card>
          <Text style={typography.sectionTitle}>Start here</Text>
          <Text style={[typography.body, styles.firstRunIntro]}>
            Rahnuma keeps your PSX holdings, budget and FIRE math on your phone and shows you the arithmetic.
          </Text>
          <Text style={styles.firstRunLine}>
            Your portfolio never leaves your phone — no account, no signup, no cloud.
          </Text>
          <Text style={styles.firstRunLine}>
            Rahnuma will never tell you to buy or sell. It restates your own plan and the price.
          </Text>
          <Text style={styles.firstRunLine}>
            Every build is a public GitHub release with a verifiable sha — install it, or read the code first.
          </Text>
          <Text style={[typography.caption, styles.firstRunCta]}>
            Import your statement or add your first holding below.
          </Text>
          <Button
            label="Add your first holding"
            onPress={() => navigation.navigate('Portfolio')}
            variant="secondary"
            style={styles.firstRunBtn}
          />
          <Button
            label="Set your monthly income and expenses"
            onPress={() => navigation.navigate('Budget')}
            variant="secondary"
            style={styles.firstRunBtn}
          />
        </Card>
      )}

      {/* Net Worth */}
      <Card>
        <Text style={typography.sectionTitle}>Net Worth</Text>
        <Text style={typography.headline}>{formatPKR(netWorth)}</Text>
        <View style={styles.row}>
          <Text style={typography.caption}>Stocks: {formatPKR(portfolioValue)}</Text>
          <Text style={typography.caption}>Cash: {formatPKR(cash)}</Text>
        </View>
        {property > 0 && <Text style={typography.caption}>Property: {formatPKR(property)}</Text>}
        {importedAssetsValue > 0 && (
          <Text style={typography.caption}>Other assets: {formatPKR(importedAssetsValue)}</Text>
        )}
      </Card>

      {/* Savings Rate */}
      <Card>
        <Text style={typography.sectionTitle}>Savings Rate This Month</Text>
        <Text style={[typography.headline, { color: savingsRate >= 20 ? colors.success : colors.warning }]}>
          {savingsRate.toFixed(1)}%
        </Text>
        <Text style={typography.caption}>
          This month: {formatPKR(totalIncome)} income, {formatPKR(monthlyExpenses)} spent
        </Text>
      </Card>

      {/* Portfolio Gain/Loss */}
      <Card>
        <Text style={typography.sectionTitle}>Portfolio Gain/Loss</Text>
        <Text style={[typography.headline, { color: portfolioGain >= 0 ? colors.success : colors.danger }]}>
          {portfolioGain >= 0 ? '+' : ''}{formatPKR(portfolioGain)}
        </Text>
        <Text style={[typography.bodyStrong, { color: portfolioGain >= 0 ? colors.success : colors.danger }]}>
          {portfolioGainPct >= 0 ? '+' : ''}{portfolioGainPct.toFixed(2)}%
        </Text>
      </Card>

      {/* FIRE Progress */}
      <Card>
        <Text style={typography.sectionTitle}>FIRE Progress</Text>
        {hasFireMath ? (
          <>
            <View style={styles.progressBarBg}>
              <View style={[styles.progressBarFill, { width: `${fireProgressPct}%` }]} />
            </View>
            <Text style={typography.caption}>
              {formatPKR(currentCorpus)} / {formatPKR(effectiveFireTarget)}
            </Text>
            <Text style={typography.caption}>
              {fireProgressPct.toFixed(1)}% of target
            </Text>
            <Text style={typography.caption}>
              {!fire.hasExpenseData
                ? 'Add your monthly expenses to project years to FIRE'
                : fire.yearsToFire > 0
                  ? `${fire.yearsToFire} years to FIRE`
                  : fire.yearsToFire === 0
                    ? 'FIRE Achieved!'
                    : 'Cannot reach FIRE at current rate'}
            </Text>
          </>
        ) : (
          <Text style={typography.caption}>
            Add your monthly expenses in Settings to see your FIRE math
          </Text>
        )}
      </Card>

      {/* Quick Actions */}
      <View style={styles.quickActions}>
        <Text style={[typography.bodyStrong, { color: colors.textSecondary, marginBottom: spacing.md }]}>Quick Links</Text>
        <Button label="Portfolio" onPress={() => navigation.navigate('Portfolio')} variant="secondary" style={styles.quickBtn} />
        <Button label="Budget" onPress={() => navigation.navigate('Budget')} variant="secondary" style={styles.quickBtn} />
        <Button label="Calculators" onPress={() => navigation.navigate('Calculators')} variant="secondary" style={styles.quickBtn} />
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: colors.background, padding: spacing.lg },
  date: { color: colors.textMuted, fontSize: 14, marginBottom: spacing.lg, marginTop: spacing.sm, fontFamily: fonts.regular },
  entryRow: { flexDirection: 'row', marginBottom: spacing.lg },
  entryBtn: { flex: 1, paddingHorizontal: spacing.md },
  entryBtnSpaced: { marginLeft: spacing.sm },
  row: { flexDirection: 'row', justifyContent: 'space-between', marginTop: spacing.sm },
  progressBarBg: {
    backgroundColor: colors.border,
    borderRadius: radius.sm,
    height: 10,
    marginVertical: spacing.md,
    overflow: 'hidden',
  },
  progressBarFill: {
    backgroundColor: colors.accent,
    height: '100%',
    borderRadius: radius.sm,
  },
  quickActions: { marginTop: spacing.sm, marginBottom: spacing.xxl },
  quickBtn: {
    marginBottom: spacing.sm,
  },
  firstRunIntro: { marginTop: spacing.sm, marginBottom: spacing.md },
  firstRunLine: {
    fontSize: 13,
    fontFamily: fonts.regular,
    color: colors.textSecondary,
    marginBottom: spacing.sm,
  },
  firstRunCta: { marginBottom: spacing.md },
  firstRunBtn: { marginTop: spacing.sm },
});
